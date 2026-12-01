#!/usr/bin/env python3
"""
exam42 — Simulateur des examens Rank 02 à 06 du nouveau tronc commun.

Le programme reproduit le déroulé de l'exam shell :
  - 4 niveaux, un exercice aléatoire par niveau ;
  - une session chronométrée (4 h par défaut) ;
  - une commande `grademe` qui compile et teste le rendu ;
  - passage au niveau suivant uniquement si les tests passent.

Les sujets et exemples proviennent de 42exam.net (rank02 à rank06).
Les tests et solutions de référence sont locaux (tests/).
"""

from __future__ import annotations

import argparse
import difflib
import json
import os
import random
import re
import shutil
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

# ---------------------------------------------------------------------------
# Chemins et constantes
# ---------------------------------------------------------------------------

PROGRAM_DIR = Path(__file__).resolve().parent
ROOT_DIR = PROGRAM_DIR.parent
BASE = PROGRAM_DIR
DATA_FILE = BASE / "data" / "rank02.json"
SPECS_FILE = BASE / "tests" / "specs.json"
TESTS_DIR = BASE / "tests"
HEADERS_DIR = TESTS_DIR / "headers"
REFS_DIR = TESTS_DIR / "refs"
HARNESS_DIR = TESTS_DIR / "harness"

# Les sessions vivent à la racine du projet, pas dans programme/.
SESSION_DIR = ROOT_DIR / "session"
STATE_FILE = SESSION_DIR / "state.json"
RENDU_ROOT = SESSION_DIR / "rendu"
BUILD_DIR = SESSION_DIR / ".exam" / "build"
ARCHIVE_DIR = ROOT_DIR / "archive"

VERSION = "2.0.0"
DEFAULT_TIME = 240  # minutes

CC = os.environ.get("CC") or shutil.which("gcc") or shutil.which("cc") or "cc"
USE_WERROR = os.environ.get("EXAM42_NO_WERROR", "0") != "1"

RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
BLUE = "\033[34m"
MAGENTA = "\033[35m"
CYAN = "\033[36m"

USE_COLOR = sys.stdout.isatty() and "NO_COLOR" not in os.environ


def col(text: str, style: str = "") -> str:
    if not USE_COLOR or not style:
        return text
    return f"{style}{text}{RESET}"


class ExamError(Exception):
    """Erreur utilisateur, affichée sans traceback."""


# ---------------------------------------------------------------------------
# Données
# ---------------------------------------------------------------------------

def load_json(path: Path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        raise ExamError(
            f"Fichier manquant : {path}\n"
            "Le dépôt est incomplet (data/ + tests/ sont nécessaires)."
        )
    except json.JSONDecodeError as exc:
        raise ExamError(f"JSON invalide dans {path} : {exc}")


def load_subjects() -> list[dict]:
    subjects = load_json(DATA_FILE)
    if not isinstance(subjects, list) or not subjects:
        raise ExamError("data/rank02.json ne contient aucun exercice.")
    subjects.sort(key=lambda s: s["id"])
    return subjects


def load_specs() -> dict:
    specs = load_json(SPECS_FILE)
    if not isinstance(specs, dict) or not specs:
        raise ExamError("tests/specs.json est vide ou invalide.")
    return specs


RANKS = {
    int(key): value
    for key, value in load_json(BASE / "data" / "ranks.json").items()
}
RANK_SUBJECTS = {}
RANK_BY_NAME = {}
RANK_LEVELS = {}
for rank_id, rank_meta in RANKS.items():
    rank_subjects = load_json(BASE / "data" / rank_meta["data"])
    rank_subjects.sort(key=lambda item: item["id"])
    RANK_SUBJECTS[rank_id] = rank_subjects
    RANK_BY_NAME[rank_id] = {item["name"]: item for item in rank_subjects}
    RANK_LEVELS[rank_id] = max(int(item["level"]) for item in rank_subjects)

SUBJECTS = RANK_SUBJECTS[2]
SUBJECT_BY_NAME = RANK_BY_NAME[2]
SPECS = load_specs()
SIGNATURE_OVERRIDES = load_json(BASE / "data" / "signatures.json")
TRANSLATIONS_FR = load_json(BASE / "data" / "translations_fr.json")
PY_RUNNER = TESTS_DIR / "python" / "runner.py"
SUBJECT_LANG = "fr"


def rank_meta(rank: int) -> dict:
    try:
        return RANKS[rank]
    except KeyError:
        raise ExamError(f"Rank inconnu : {rank}. Choisis parmi : "
                        + ", ".join(str(r) for r in sorted(RANKS)))


def rank_title(rank: int) -> str:
    return rank_meta(rank)["title"]


def subjects_for_rank(rank: int) -> list[dict]:
    return RANK_SUBJECTS[rank]


def subjects_for_level(level: int, rank: int = 2) -> list[dict]:
    return [s for s in RANK_SUBJECTS[rank] if int(s["level"]) == level]


def get_subject(name: str, rank: int = 2) -> dict:
    try:
        return RANK_BY_NAME[rank][name]
    except KeyError:
        raise ExamError(f"Exercice inconnu dans le rank {rank} : {name}")


def get_spec(name: str) -> dict:
    try:
        return SPECS[name]
    except KeyError:
        raise ExamError(f"Pas de tests pour l'exercice : {name}")


def work_dir(state: dict) -> Path:
    """Dossier de travail de l'exercice courant."""
    return RENDU_ROOT / state["current"]


def allowed_functions(subject: dict) -> str:
    match = re.search(r"Allowed functions[ \t]*:[ \t]*(.*)", subject["description"]["en"])
    if not match:
        return "-"
    value = match.group(1).strip()
    return value if value else "(aucune)"


def constraints_text(subject: dict, rank: int = 2) -> str:
    if rank == 2:
        return f"Fonctions autorisées : {allowed_functions(subject)}"
    parts = []
    forbidden = subject.get("forbidden") or []
    if forbidden:
        parts.append("Fonctions interdites : " + ", ".join(str(x) for x in forbidden))
    if subject.get("unverified"):
        parts.append("Sujet non vérifié par la communauté")
    return "  ·  ".join(parts) if parts else "Pas de contrainte particulière"


def clean_subject(subject: dict, lang: str | None = None,
                  rank: int = 2) -> str:
    lang = lang or SUBJECT_LANG
    if rank == 2 and lang == "fr":
        text = TRANSLATIONS_FR.get(subject["name"], "").strip()
        if not text:
            text = subject["description"]["en"].strip()
    else:
        text = (subject["description"].get(lang)
                or subject["description"]["en"]).strip()
    # Certains sujets du site sont encapsulés dans un bloc Markdown.
    text = re.sub(r"^##\s*Subject\s*\n+", "", text, flags=re.IGNORECASE)
    text = re.sub(r"^```[a-zA-Z0-9_+-]*\s*\n", "", text)
    text = re.sub(r"\n```\s*$", "", text)
    text = text.strip()
    signature = format_signature(subject)
    normalized_text = " ".join(text.split())
    if (signature and not signature.startswith("(")
            and " ".join(signature.split()) not in normalized_text):
        text += f"\n\nPrototype :\n{signature}"
    return text


def subject_text(subject: dict, lang: str | None = None,
                 rank: int = 2) -> str:
    return clean_subject(subject, lang, rank)


def format_signature(subject: dict) -> str:
    sig = SIGNATURE_OVERRIDES.get(
        subject["name"], subject.get("signature", "")
    )
    if not sig:
        return "(voir le sujet)"
    if "\n" in sig:
        return "\n".join(line.rstrip() for line in sig.strip().splitlines())
    return " ".join(sig.split())


def expected_files(subject: dict, rank: int = 2) -> str:
    """Nom de fichier propre, y compris pour les sujets de type *.c."""
    if rank != 2:
        return subject.get("file", "")
    spec = SPECS.get(subject["name"])
    if spec and spec.get("files"):
        return ", ".join(spec["files"])
    return subject.get("file", "").rstrip(",")


# ---------------------------------------------------------------------------
# État de session
# ---------------------------------------------------------------------------

def now_iso() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def read_state() -> dict | None:
    if not STATE_FILE.exists():
        return None
    try:
        with open(STATE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError) as exc:
        raise ExamError(f"État de session illisible : {exc}")


def write_state(state: dict) -> None:
    SESSION_DIR.mkdir(parents=True, exist_ok=True)
    tmp = STATE_FILE.with_suffix(".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2, ensure_ascii=False)
        f.write("\n")
    os.replace(tmp, STATE_FILE)


def remaining_seconds(state: dict) -> int | None:
    if state.get("mode") != "exam" or not state.get("deadline"):
        return None
    return max(0, int(state["deadline"] - time.time()))


def fmt_duration(seconds: int | None) -> str:
    if seconds is None:
        return "illimité"
    hours, rem = divmod(max(0, int(seconds)), 3600)
    minutes, secs = divmod(rem, 60)
    return f"{hours:02d}:{minutes:02d}:{secs:02d}"


def is_over(state: dict) -> bool:
    return bool(state.get("passed") or state.get("failed") or state.get("aborted"))


def refresh_state(state: dict | None) -> dict | None:
    """Marque la session comme échouée si le temps est écoulé."""
    if not state or is_over(state):
        return state
    if state.get("mode") == "exam" and state.get("deadline"):
        if time.time() >= state["deadline"]:
            state["failed"] = True
            state["ended_at"] = now_iso()
            state["end_reason"] = "timeout"
            write_state(state)
    return state


def require_session() -> dict:
    state = read_state()
    if not state:
        raise ExamError(
            "Aucune session en cours.\n"
            "Lance : ./exam42 start          (examen chronométré)\n"
            "ou    : ./exam42 start --practice --level 2"
        )
    state = refresh_state(state)
    return state


# ---------------------------------------------------------------------------
# Création de session
# ---------------------------------------------------------------------------

def display_path(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT_DIR))
    except ValueError:
        return str(path)


def archive_session() -> Path:
    dest_root = ARCHIVE_DIR
    dest_root.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    dest = dest_root / stamp
    suffix = 2
    while dest.exists():
        dest = dest_root / f"{stamp}-{suffix}"
        suffix += 1
    shutil.move(str(SESSION_DIR), str(dest))
    return dest


def pick_exercise(
    rank: int,
    level: int,
    seed: int,
    salt: int,
    exclude: str | None = None,
) -> str:
    pool = [s["name"] for s in subjects_for_level(level, rank)]
    if not pool:
        raise ExamError(f"Aucun exercice au niveau {level} du rank {rank}.")
    rng = random.Random(f"{seed}:{level}:{salt}")
    name = rng.choice(pool)
    if exclude and len(pool) > 1 and name == exclude:
        name = pool[(pool.index(name) + 1) % len(pool)]
    return name


def c_template(subject: dict) -> str:
    return (
        "/*\n"
        f"** EXAM RANK 02 — {subject['name']} — niveau {subject['level']}\n"
        f"** Fichier attendu : {expected_files(subject, 2)}\n"
        f"** Fonctions autorisées : {allowed_functions(subject)}\n"
        "** Sujet complet : session/subject.txt\n"
        "*/\n"
    )


def python_template(subject: dict, rank: int) -> str:
    constraints = constraints_text(subject, rank)
    return (
        f"# RANK {rank:02d} — {subject['name']} — niveau {subject['level']}\n"
        f"# Fichier attendu : {subject['file']}\n"
        f"# {constraints}\n"
        "# Sujet complet : session/subject.txt\n"
    )


def materialize(state: dict, reset_rendu: bool = False) -> None:
    rank = int(state.get("rank", 2))
    subject = get_subject(state["current"], rank)
    spec = SPECS.get(subject["name"]) if rank == 2 else None
    work = work_dir(state)

    if reset_rendu and work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True, exist_ok=True)

    fr_content = subject_text(subject, "fr", rank) + "\n"
    en_content = subject_text(subject, "en", rank) + "\n"
    selected = en_content if SUBJECT_LANG == "en" else fr_content
    (SESSION_DIR / "subject.txt").write_text(selected, encoding="utf-8")
    (SESSION_DIR / "subject.fr.txt").write_text(fr_content, encoding="utf-8")
    (SESSION_DIR / "subject.en.txt").write_text(en_content, encoding="utf-8")
    (work / "subject.txt").write_text(selected, encoding="utf-8")
    (work / "subject.fr.txt").write_text(fr_content, encoding="utf-8")
    (work / "subject.en.txt").write_text(en_content, encoding="utf-8")

    # Fichiers attendus, dans le dossier de l'exercice.
    if rank == 2:
        files = spec.get("files", [])
        for filename in files:
            path = work / filename
            if path.exists():
                continue
            if filename.endswith(".c"):
                path.write_text(c_template(subject), encoding="utf-8")
            else:
                src = HEADERS_DIR / filename
                if src.exists():
                    shutil.copyfile(src, path)
                else:
                    path.write_text("", encoding="utf-8")
        # Headers fournis par le sujet (ft_list.h, list.h, flood_fill.h...).
        for header in spec.get("headers", []):
            src = HEADERS_DIR / header
            dst = work / header
            if src.exists() and not dst.exists():
                shutil.copyfile(src, dst)
    else:
        path = work / subject["file"]
        if not path.exists():
            path.write_text(python_template(subject, rank), encoding="utf-8")

    readme = SESSION_DIR / "LISEZMOI.txt"
    readme.write_text(
        f"SESSION EXAM {rank_title(rank).upper()}\n"
        "====================\n\n"
        "Chaque exercice a son propre dossier :\n"
        "  session/rendu/<exercice>/<fichier>\n"
        "Les dossiers des exercices précédents sont conservés.\n\n"
        "Commandes :\n"
        "  ./exam42 subject        afficher le sujet courant\n"
        "  ./exam42 grademe        tester le rendu\n"
        "  ./exam42 status         état de la session et chrono\n"
        "  ./exam42 list --rank " + str(rank) + "   exercices de ce rank\n"
        "  ./exam42 show <nom>     sujet d'un exercice précis\n"
        "  ./exam42 new            (entraînement) autre exercice\n"
        "  ./exam42 abort          abandonner l'examen\n\n"
        "Dossier courant : session/rendu/" + state["current"] + "/\n"
        "Sujet courant   : session/subject.txt\n",
        encoding="utf-8",
    )


def create_session(
    mode: str,
    rank: int,
    level: int,
    exercise: str | None,
    duration: int,
    seed: int,
    force: bool,
) -> dict:
    rank_meta(rank)
    if SESSION_DIR.exists():
        non_empty = (
            STATE_FILE.exists()
            or (RENDU_ROOT.exists() and any(RENDU_ROOT.iterdir()))
        )
        if non_empty:
            if not force:
                raise ExamError(
                    "Une session existe déjà dans ./session.\n"
                    "Relance avec --force pour l'archiver et en démarrer une nouvelle.\n"
                    f"Session actuelle : {display_current()}"
                )
            archived = archive_session()
            print(col(f"Ancienne session archivée dans {display_path(archived)}", DIM))
        else:
            shutil.rmtree(SESSION_DIR)

    SESSION_DIR.mkdir(parents=True)
    RENDU_ROOT.mkdir(parents=True)

    if exercise:
        subject = get_subject(exercise, rank)
        level = int(subject["level"])
        name = exercise
    else:
        name = pick_exercise(rank, level, seed, 0)

    started = time.time()
    state = {
        "version": 1,
        "mode": mode,
        "created_at": now_iso(),
        "started_at": started,
        "deadline": started + duration * 60 if mode == "exam" else None,
        "duration_min": duration if mode == "exam" else None,
        "seed": seed,
        "rank": rank,
        "language": rank_meta(rank)["language"],
        "levels_total": RANK_LEVELS[rank],
        "current_level": level,
        "current": name,
        "completed": [],
        "attempts": {},
        "history": [],
        "passed": False,
        "failed": False,
        "aborted": False,
        "ended_at": None,
        "end_reason": None,
        "pick_count": 0,
        "practice_passed": False,
    }
    write_state(state)
    materialize(state)
    return state


# ---------------------------------------------------------------------------
# Affichage
# ---------------------------------------------------------------------------

LEVEL_COLORS = {1: GREEN, 2: CYAN, 3: YELLOW, 4: MAGENTA}


def level_tag(level: int) -> str:
    return col(f"L{level}", LEVEL_COLORS.get(level, "") + BOLD)


def display_current() -> str:
    state = read_state()
    if not state:
        return "aucune"
    rank = int(state.get("rank", 2))
    return (f"{state['current']} (rank {rank:02d}, "
            f"niveau {state['current_level']}/{state.get('levels_total', RANK_LEVELS[rank])})")


def print_banner() -> None:
    print()
    print(col("  42 EXAM  ·  NOUVEAU TRONC COMMUN", BOLD + CYAN))
    print(col("  Simulateur multi-rank — sujets de 42exam.net", DIM))
    print()


def print_status(state: dict) -> None:
    rank = int(state.get("rank", 2))
    subject = get_subject(state["current"], rank)
    levels_total = int(state.get("levels_total", RANK_LEVELS[rank]))
    rem = remaining_seconds(state)
    if state.get("passed"):
        etat = col("RÉUSSI", GREEN + BOLD)
    elif state.get("aborted"):
        etat = col("ABANDONNÉ", YELLOW + BOLD)
    elif state.get("failed"):
        etat = col("ÉCHEC (temps écoulé)" if state.get("end_reason") == "timeout"
                   else "ÉCHEC", RED + BOLD)
    else:
        etat = col("EN COURS", BOLD)

    if state.get("mode") == "exam":
        mode = f"examen ({state.get('duration_min', DEFAULT_TIME)} min)"
        temps = fmt_duration(rem)
    else:
        mode = "entraînement (sans chrono)"
        temps = "illimité"

    validated = state.get("completed", [])
    val_txt = f"{len(validated)}/{levels_total}"
    if validated:
        val_txt += " — " + ", ".join(c["name"] for c in validated)

    language = "Python 3" if rank_meta(rank)["language"] == "python" else "C"
    print(col("┌─ SESSION ─────────────────────────────────────────────", BOLD))
    print(f"│ Rank          : {rank_title(rank)}")
    print(f"│ Langage       : {language}")
    print(f"│ Mode          : {mode}")
    print(f"│ État          : {etat}")
    print(f"│ Niveau        : {state['current_level']}/{levels_total}")
    print(f"│ Exercice      : {col(subject['name'], BOLD + CYAN)}  "
          f"[{subject['difficulty']}]")
    print(f"│ Fichier       : session/rendu/{subject['name']}/"
          f"{expected_files(subject, rank)}")
    print(f"│ Temps restant : {col(temps, BOLD)}")
    print(f"│ Validés       : {val_txt}")
    print(f"│ Tentatives    : {state.get('attempts', {}).get(subject['name'], 0)}")
    print(col("└───────────────────────────────────────────────────────", BOLD))
    print()


def print_subject(subject: dict, raw: bool = False,
                  lang: str | None = None, rank: int = 2) -> None:
    lang = lang or SUBJECT_LANG
    if raw:
        filename = "subject.en.txt" if lang == "en" else "subject.fr.txt"
        path = SESSION_DIR / filename
        if not path.exists():
            path = SESSION_DIR / "subject.txt"
        if path.exists() and path.read_text(encoding="utf-8").strip():
            print(path.read_text(encoding="utf-8"))
            return
    print(col(f"═══ {subject['name']}  ·  {rank_title(rank)}  ·  "
              f"niveau {subject['level']}  ·  {subject['difficulty']} ═══",
              BOLD + CYAN))
    print(col(f"Fichier attendu : {expected_files(subject, rank)}", DIM))
    print(col(constraints_text(subject, rank), DIM))
    if rank != 2:
        print(col("Prototype :", DIM))
        for line in format_signature(subject).splitlines():
            print(col("  " + line, DIM))
    print()
    print(subject_text(subject, lang, rank))
    print()
    if lang == "fr":
        print(col("Version française — original anglais : ajoute --en", DIM))
        print()


def print_ranks() -> None:
    print()
    print(col("RANKS DISPONIBLES — nouveau tronc commun", BOLD + CYAN))
    print()
    for rank in sorted(RANKS):
        meta = RANKS[rank]
        count = len(RANK_SUBJECTS[rank])
        language = "Python 3" if meta["language"] == "python" else "C"
        print(
            f"  {rank:02d}  {meta['title']:<20} {count:>2} exercices   "
            f"{RANK_LEVELS[rank]} niveaux   {language}"
        )
    print()
    print(col("Exemple : ./exam42 start --rank 3", DIM))
    print()


def print_list(level: int | None = None, rank: int = 2) -> None:
    meta = rank_meta(rank)
    language = "Python 3" if meta["language"] == "python" else "C"
    print()
    print(col(f"RANK {rank:02d} — {len(RANK_SUBJECTS[rank])} exercices {language}",
              BOLD + CYAN))
    print()
    levels = [level] if level else list(range(1, RANK_LEVELS[rank] + 1))
    state = read_state()
    current = state.get("current") if state and int(state.get("rank", 2)) == rank else None
    for lvl in levels:
        items = subjects_for_level(lvl, rank)
        if not items:
            continue
        print(col(f"NIVEAU {lvl} — {len(items)} exercices", BOLD + LEVEL_COLORS.get(lvl, "")))
        for s in items:
            name = s["name"]
            marker = col("  ← courant", YELLOW) if current == name else ""
            sig = format_signature(s).splitlines()[0]
            if len(sig) > 46:
                sig = sig[:43] + "..."
            print(
                f"  [{s['id']:02d}] {name:<26} {expected_files(s, rank):<26} "
                f"{s['difficulty']:<7} {sig}{marker}"
            )
        print()


def print_help() -> None:
    print(
        f"""Commandes :

  ./exam42 ranks                 lister les ranks disponibles (02 à 06)
  ./exam42 start [options]       démarrer un examen chronométré
      --rank <2-6>               rank à lancer (menu interactif sinon)
      --time <minutes>           durée (défaut : {DEFAULT_TIME} min)
      --seed <nombre>            exercices reproductibles
      --force                    archiver la session existante
      --no-shell                 ne pas entrer dans le shell interactif

  ./exam42 start --rank 3 --practice [--level N] [--exercise nom]
                                 mode entraînement, sans chrono

  ./exam42 grademe               tester l'exercice courant
  ./exam42 status                état, rank, niveau, temps restant
  ./exam42 subject               afficher le sujet courant
  ./exam42 list [niveau] --rank N   exercices d'un rank, par niveau
  ./exam42 show <nom> [--rank N]    sujet complet d'un exercice
  ./exam42 new [niveau]          (entraînement) tirer un autre exercice
  ./exam42 abort --force         abandonner la session
  ./exam42 reset --force         archiver la session dans archive/

  ./exam42                       shell interactif si une session existe

Déroulé : un exercice par niveau, nombre de niveaux variable selon le rank
(02 : 4, 03 : 6, 04 : 4, 05 : 3, 06 : 2). Un niveau n'est validé que si
TOUS les tests passent.

Langue : sujets en français par défaut ; `--en` pour l'original anglais,
`--fr` pour revenir au français.
"""
    )


def print_passed(state: dict) -> None:
    used = int(time.time() - state["started_at"])
    rank = int(state.get("rank", 2))
    total = int(state.get("levels_total", RANK_LEVELS[rank]))
    width = 54
    lines = [
        f"EXAM {rank_title(rank).upper()} — RÉUSSI !",
        f"{total}/{total} niveaux validés en {fmt_duration(used)}",
    ]
    print()
    print(col("╔" + "═" * width + "╗", GREEN + BOLD))
    for line in lines:
        print(col("║" + line.center(width) + "║", GREEN + BOLD))
    print(col("╚" + "═" * width + "╝", GREEN + BOLD))
    print()
    for item in state.get("completed", []):
        print(f"  ✓ niveau {item['level']} : {item['name']}")
    print()


def print_timeout(state: dict) -> None:
    rank = int(state.get("rank", 2))
    total = int(state.get("levels_total", RANK_LEVELS[rank]))
    print()
    print(col("Temps écoulé — examen terminé.", RED + BOLD))
    print(f"Niveaux validés : {len(state.get('completed', []))}/{total}")
    print("La session reste consultable avec ./exam42 status.")
    print("Nouvelle tentative : ./exam42 start --force")
    print()


# ---------------------------------------------------------------------------
# Compilation et exécution
# ---------------------------------------------------------------------------

def compiler_flags() -> list[str]:
    flags = [CC, "-Wall", "-Wextra", "-std=c99"]
    if USE_WERROR:
        flags.append("-Werror")
    return flags


def short_error(text: str) -> str:
    return text.replace(str(ROOT_DIR) + "/", "")


def compile_binary(
    sources: list[Path],
    output: Path,
    include_dirs: list[Path],
) -> tuple[bool, str]:
    cmd = compiler_flags()
    for directory in include_dirs:
        cmd += ["-I", str(directory)]
    cmd += [str(src) for src in sources]
    cmd += ["-o", str(output)]
    try:
        proc = subprocess.run(
            cmd, capture_output=True, text=True, timeout=30
        )
    except FileNotFoundError:
        raise ExamError(
            f"Compilateur introuvable : {CC}\n"
            "Installe gcc (ou définis la variable CC)."
        )
    except subprocess.TimeoutExpired:
        return False, "Compilation interrompue après 30 secondes."
    if proc.returncode != 0:
        return False, short_error(proc.stderr or proc.stdout)
    return True, ""


def run_binary(path: Path, args: list[str], timeout: float = 5.0):
    try:
        proc = subprocess.run(
            [str(path)] + args,
            cwd=str(BUILD_DIR),
            capture_output=True,
            timeout=timeout,
        )
        return proc.returncode, proc.stdout, proc.stderr, False
    except subprocess.TimeoutExpired:
        return -999, b"", b"timeout", True


def escape_text(text: str) -> str:
    """Rend visibles les octets de contrôle (NUL, tabulation, CR...)."""
    out = []
    for char in text:
        code = ord(char)
        if char == "\t":
            out.append("\\t")
        elif char == "\r":
            out.append("\\r")
        elif char == "\0":
            out.append("\\0")
        elif code < 32 or code == 127:
            out.append(f"\\x{code:02x}")
        else:
            out.append(char)
    return "".join(out)


def output_lines(data: bytes) -> list[str]:
    text = data.decode("utf-8", "backslashreplace")
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines = lines[:-1]
    return [escape_text(line) + "$" for line in lines]


def visible_output(data: bytes, limit: int = 12000) -> str:
    text = data.decode("utf-8", "backslashreplace")
    if len(text) > limit:
        text = text[:limit] + "\n[... sortie tronquée ...]"
    if text == "":
        return "(sortie vide)"
    lines = text.split("\n")
    final_newline = text.endswith("\n")
    if final_newline:
        lines = lines[:-1]
    rendered = "\n".join(escape_text(line) + "$" for line in lines)
    if not final_newline:
        rendered += "\n\\ No newline at end of output"
    return rendered


def byte_name(value: int) -> str:
    if value == 0:
        return "NUL"
    if value == 9:
        return "tabulation"
    if value == 10:
        return "newline"
    if value == 13:
        return "retour chariot"
    if 32 <= value < 127:
        return repr(chr(value))
    return "octet non imprimable"


def hex_preview(data: bytes, index: int) -> str:
    if len(data) <= 48:
        start = 0
        chunk = data
    else:
        start = max(0, index - 8)
        chunk = data[start:start + 40]
    rendered = " ".join(f"{byte:02x}" for byte in chunk)
    if start:
        rendered = f"[{start}] " + rendered
    if start + len(chunk) < len(data):
        rendered += " ..."
    return rendered


def show_byte_difference(expected: bytes, got: bytes) -> None:
    """Explique une différence invisible (NUL, CR, tabulation...)."""
    if expected == got:
        return
    common = min(len(expected), len(got))
    index = common
    for i in range(common):
        if expected[i] != got[i]:
            index = i
            break

    if index < len(expected):
        exp = f"0x{expected[index]:02x} ({byte_name(expected[index])})"
    else:
        exp = "fin de sortie"
    if index < len(got):
        obt = f"0x{got[index]:02x} ({byte_name(got[index])})"
    else:
        obt = "fin de sortie"

    print(col("  Diagnostic binaire :", BOLD))
    print(f"  Première différence à l'octet {index} : attendu {exp}, obtenu {obt}.")
    print(f"  Longueur : attendu {len(expected)} octet(s), obtenu {len(got)} octet(s).")
    print("  Attendu (hex) : " + hex_preview(expected, index))
    print("  Obtenu  (hex) : " + hex_preview(got, index))


def display_args(args: list[str]) -> str:
    def quote(value: str) -> str:
        if value == "":
            return '""'
        if any(c in value for c in " \t'\"$*?[]{}()!&|;<>"):
            return '"' + value.replace('"', '\\"') + '"'
        return value

    text = " ".join(quote(a) for a in args)
    if len(text) > 110:
        text = text[:107] + "..."
    return text


def show_diff(expected: bytes, got: bytes) -> None:
    diff = list(
        difflib.unified_diff(
            output_lines(expected),
            output_lines(got),
            fromfile="attendu",
            tofile="rendu",
            lineterm="",
        )
    )
    if not diff:
        return
    print(col("  Diff :", BOLD))
    for line in diff[:100]:
        if line.startswith("+") and not line.startswith("+++"):
            print(col("  " + line, GREEN))
        elif line.startswith("-") and not line.startswith("---"):
            print(col("  " + line, RED))
        else:
            print("  " + line)
    if len(diff) > 100:
        print(col("  [... diff tronqué ...]", DIM))


def norminette_check(directory: Path) -> None:
    norm = shutil.which("norminette")
    if not norm:
        return
    files = sorted(
        [p for p in directory.rglob("*") if p.suffix in (".c", ".h")]
    )
    if not files:
        return
    try:
        proc = subprocess.run(
            [norm] + [str(p) for p in files],
            capture_output=True,
            text=True,
            timeout=30,
        )
    except (OSError, subprocess.TimeoutExpired):
        return
    output = (proc.stdout or "") + (proc.stderr or "")
    if proc.returncode == 0:
        print(f"Norminette ................ {col('OK', GREEN)}")
        return
    print(f"Norminette ................ {col('anomalies (non bloquant)', YELLOW)}")
    for line in short_error(output).splitlines()[:12]:
        print("  " + line)


def record_result(state: dict, passed: bool) -> None:
    name = state["current"]
    state["attempts"][name] = state.get("attempts", {}).get(name, 0) + 1
    state.setdefault("history", []).append(
        {
            "name": name,
            "level": state["current_level"],
            "result": "pass" if passed else "fail",
            "at": now_iso(),
        }
    )
    write_state(state)


def award_pass(state: dict) -> None:
    rank = int(state.get("rank", 2))
    total = int(state.get("levels_total", RANK_LEVELS[rank]))
    subject = get_subject(state["current"], rank)
    level = state["current_level"]
    # Le dossier de l'exercice reste en place ; on y ajoute juste un marqueur.
    marker = work_dir(state) / ".validated"
    marker.write_text(
        f"Validé le {now_iso()} — niveau {level} — {subject['name']}\n",
        encoding="utf-8",
    )
    already = any(
        item.get("name") == state["current"] for item in state.get("completed", [])
    )
    if not already:
        state.setdefault("completed", []).append(
            {"level": level, "name": state["current"], "at": now_iso()}
        )
    state["practice_passed"] = True

    if state.get("mode") == "exam":
        if level >= total:
            state["passed"] = True
            state["ended_at"] = now_iso()
            state["end_reason"] = "passed"
            write_state(state)
            print()
            print(col(f"✅ {subject['name']} validé.", GREEN + BOLD))
            print_passed(state)
            return

        next_level = level + 1
        state["pick_count"] = state.get("pick_count", 0) + 1
        next_name = pick_exercise(
            rank, next_level, state["seed"], state["pick_count"], exclude=None
        )
        state["current_level"] = next_level
        state["current"] = next_name
        state["practice_passed"] = False
        write_state(state)
        materialize(state)
        print()
        print(col(f"✅ {subject['name']} validé — niveau {level}/{total}.", GREEN + BOLD))
        print(f"Nouvel exercice : {col(next_name, BOLD + CYAN)} "
              f"(niveau {next_level}/{total})")
        print(f"Fichier à rendre : session/rendu/{next_name}/"
              f"{expected_files(get_subject(next_name, rank), rank)}")
        print("Tape `subject` pour afficher le sujet, puis `grademe` pour tester.")
        print()
        return

    write_state(state)
    print()
    print(col(f"✅ {subject['name']} validé (entraînement).", GREEN + BOLD))
    print("Tape `new` pour tirer un autre exercice du même niveau.")
    print()


def grade_python(state: dict, rank: int, subject: dict, name: str,
                 levels_total: int) -> bool:
    work = work_dir(state)
    source = work / subject["file"]
    if not source.exists():
        print(col(f"Fichier manquant : {source.relative_to(ROOT_DIR)}", RED + BOLD))
        record_result(state, False)
        return False

    if BUILD_DIR.exists():
        shutil.rmtree(BUILD_DIR)
    BUILD_DIR.mkdir(parents=True, exist_ok=True)
    examples_path = BUILD_DIR / "examples.json"
    examples_path.write_text(
        json.dumps(subject.get("examples", []), ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    print("Chargement du module .......", end=" ", flush=True)
    try:
        proc = subprocess.run(
            [sys.executable, str(PY_RUNNER), str(source), str(examples_path)],
            capture_output=True,
            text=True,
            timeout=20,
        )
    except subprocess.TimeoutExpired:
        print(col("ÉCHEC", RED + BOLD))
        print("  Le module met plus de 20 secondes à s'exécuter.")
        record_result(state, False)
        return False

    try:
        result = json.loads(proc.stdout)
    except json.JSONDecodeError:
        print(col("ÉCHEC", RED + BOLD))
        print("  Sortie du harnais illisible.")
        if proc.stdout:
            print(proc.stdout[:2000])
        if proc.stderr:
            print(proc.stderr[:2000])
        record_result(state, False)
        return False

    if result.get("import_error"):
        print(col("ÉCHEC", RED + BOLD))
        print("  Le fichier ne peut pas être importé :")
        for line in result["import_error"].splitlines()[:30]:
            print("  " + line)
        record_result(state, False)
        return False

    print(col("OK", GREEN))
    cases = result.get("cases", [])
    total = len(cases)
    failures = []
    for case in cases:
        ok_case = bool(case.get("ok"))
        label = "OK" if ok_case else "FAIL"
        style = GREEN if ok_case else RED + BOLD
        source_line = " ".join(str(case.get("input", "")).split())
        if len(source_line) > 100:
            source_line = source_line[:97] + "..."
        print(
            f"  test {case.get('index', 0):02d}/{total:02d}  "
            f"{col(label, style):<16}  {source_line}"
        )
        if not ok_case:
            failures.append(case)

    if not failures:
        if state.get("mode") == "exam":
            if state.get("deadline") and time.time() >= state["deadline"]:
                state["failed"] = True
                state["ended_at"] = now_iso()
                state["end_reason"] = "timeout"
                write_state(state)
                print_timeout(state)
                return False
        record_result(state, True)
        award_pass(state)
        return True

    print()
    print(col(f"❌ Échec : {len(failures)} test(s) sur {total} non valide(s).",
              RED + BOLD))
    for case in failures[:3]:
        print()
        print(col(f"── test {case.get('index', 0):02d} ─────────────────────────────",
                  BOLD))
        print(case.get("input", ""))
        if case.get("error"):
            print(col("  Erreur :", BOLD))
            for line in str(case["error"]).splitlines()[:15]:
                print("  " + line)
        else:
            print(col("  Attendu :", BOLD))
            print("  " + str(case.get("expected", "")))
            print(col("  Obtenu  :", BOLD))
            print("  " + str(case.get("got", "")))
        if case.get("stdout"):
            print(col("  Sortie du programme :", DIM))
            for line in str(case["stdout"]).splitlines()[:8]:
                print("  " + line)
    if len(failures) > 3:
        print(col(f"\n[... {len(failures) - 3} autre(s) test(s) en échec ...]", DIM))
    print()
    print(col("Relance `grademe` après correction. Le chrono continue.", YELLOW))
    print()
    record_result(state, False)
    return False


def grade_current(state: dict) -> bool:
    rank = int(state.get("rank", 2))
    subject = get_subject(state["current"], rank)
    name = state["current"]
    levels_total = int(state.get("levels_total", RANK_LEVELS[rank]))

    if state.get("passed"):
        print(col("Examen déjà réussi. Lance une nouvelle session avec --force.", GREEN))
        return True
    if state.get("failed"):
        print_timeout(state)
        return False
    if state.get("aborted"):
        print(col("Session abandonnée.", YELLOW))
        return False

    print()
    print(col(f"═══ GRADEME — {name} ({rank_title(rank)}, "
              f"niveau {state['current_level']}/{levels_total}) ═══",
              BOLD + CYAN))
    print()

    if state.get("mode") == "exam" and remaining_seconds(state) == 0:
        state["failed"] = True
        state["ended_at"] = now_iso()
        state["end_reason"] = "timeout"
        write_state(state)
        print_timeout(state)
        return False

    if rank != 2:
        return grade_python(state, rank, subject, name, levels_total)

    spec = get_spec(state["current"])
    work = work_dir(state)

    # Vérifie la présence des fichiers attendus.
    missing = [
        f for f in spec.get("files", []) if not (work / f).exists()
    ]
    if missing:
        print(col("Fichier(s) manquant(s) : " + ", ".join(missing), RED + BOLD))
        record_result(state, False)
        return False

    if BUILD_DIR.exists():
        shutil.rmtree(BUILD_DIR)
    BUILD_DIR.mkdir(parents=True, exist_ok=True)

    student_sources = [
        work / f for f in spec.get("files", []) if f.endswith(".c")
    ]
    if spec["type"] == "function":
        student_sources.append(HARNESS_DIR / spec["harness"])

    student_bin = BUILD_DIR / "student"
    ok, error = compile_binary(
        student_sources, student_bin, [work, REFS_DIR]
    )
    if not ok:
        print(f"Compilation ............... {col('ÉCHEC', RED + BOLD)}")
        print()
        for line in error.splitlines()[:40]:
            print("  " + line)
        print()
        print(col("Corrige les erreurs de compilation puis relance `grademe`.", YELLOW))
        record_result(state, False)
        return False

    print(f"Compilation ............... {col('OK', GREEN)}")

    # Compile la référence (même harnais, sortie attendue).
    ref_sources = [REFS_DIR / f for f in spec.get("files", []) if f.endswith(".c")]
    if spec["type"] == "function":
        ref_sources.append(HARNESS_DIR / spec["harness"])
    ref_bin = BUILD_DIR / "reference"
    ok, error = compile_binary(ref_sources, ref_bin, [REFS_DIR])
    if not ok:
        print(col("ERREUR INTERNE : la référence ne compile pas.", RED + BOLD))
        print(error[:2000])
        return False

    failures = []
    total = 0

    if spec["type"] == "program":
        cases = spec.get("cases", [])
        total = len(cases)
        for idx, case in enumerate(cases, 1):
            args = case.get("args", [])
            rc_ref, out_ref, _, _ = run_binary(ref_bin, args)
            if rc_ref != 0:
                print(col(f"ERREUR INTERNE : la référence échoue sur le test {idx}.", RED))
                return False
            rc_st, out_st, _, timed_out = run_binary(student_bin, args)
            ok_case = (not timed_out and rc_st == rc_ref and out_st == out_ref)
            label = "OK" if ok_case else "FAIL"
            style = GREEN if ok_case else RED + BOLD
            print(
                f"  test {idx:02d}/{total:02d}  {col(label, style):<16}  "
                f"$> ./{name} {display_args(args)}"
            )
            if not ok_case:
                failures.append((idx, args, rc_ref, out_ref, rc_st, out_st, timed_out))
    else:
        total = int(spec.get("test_count", 1))
        rc_ref, out_ref, _, _ = run_binary(ref_bin, [])
        rc_st, out_st, _, timed_out = run_binary(student_bin, [])
        ok_case = (not timed_out and rc_st == rc_ref and out_st == out_ref)
        label = "OK" if ok_case else "FAIL"
        style = GREEN if ok_case else RED + BOLD
        print(f"  tests unitaires ({total} cas) ... {col(label, style)}")
        if not ok_case:
            failures.append((0, [], rc_ref, out_ref, rc_st, out_st, timed_out))

    norminette_check(work)

    if not failures:
        if state.get("mode") == "exam":
            if state.get("deadline") and time.time() >= state["deadline"]:
                state["failed"] = True
                state["ended_at"] = now_iso()
                state["end_reason"] = "timeout"
                write_state(state)
                print_timeout(state)
                return False
        record_result(state, True)
        award_pass(state)
        return True

    print()
    print(col(f"❌ Échec : {len(failures)} test(s) sur {total} non valide(s).", RED + BOLD))
    for idx, args, rc_ref, out_ref, rc_st, out_st, timed_out in failures[:3]:
        print()
        print(col(f"── test {idx:02d} ─────────────────────────────────────", BOLD))
        if args:
            print(f"$> ./{name} {display_args(args)}")
        if timed_out:
            print(col("  Le programme ne termine pas (timeout 5 s).", RED))
            continue
        if rc_st != rc_ref:
            print(col(f"  Code de sortie : attendu {rc_ref}, obtenu {rc_st}", YELLOW))
        print(col("  Attendu :", BOLD))
        for line in visible_output(out_ref).splitlines():
            print("  " + line)
        print(col("  Obtenu :", BOLD))
        for line in visible_output(out_st).splitlines():
            print("  " + line)
        if out_st != out_ref:
            show_byte_difference(out_ref, out_st)
        if spec["type"] == "function":
            show_diff(out_ref, out_st)
    if len(failures) > 3:
        print(col(f"\n[... {len(failures) - 3} autre(s) test(s) en échec non affiché(s) ...]", DIM))
    print()
    print(col("Relance `grademe` après correction. Le chrono continue.", YELLOW))
    print()
    record_result(state, False)
    return False


# ---------------------------------------------------------------------------
# Commandes
# ---------------------------------------------------------------------------

def choose_rank(default: int = 2) -> int:
    if not sys.stdin.isatty():
        return default
    print_ranks()
    while True:
        answer = input(f"Quel rank lancer ? [{default}] ").strip()
        if not answer:
            return default
        try:
            value = int(answer)
        except ValueError:
            print(col("Entre un numéro de rank.", RED))
            continue
        if value in RANKS:
            return value
        print(col(f"Rank inconnu. Choisis parmi : {', '.join(map(str, sorted(RANKS)))}", RED))


def cmd_start(args: argparse.Namespace) -> int:
    if not args.practice and (args.level is not None or args.exercise):
        raise ExamError("--level et --exercise sont réservés au mode --practice.")
    if args.practice and args.time != DEFAULT_TIME:
        raise ExamError("--time n'a pas de sens en mode --practice.")

    if args.rank is None:
        rank = choose_rank(2)
    else:
        rank = args.rank
    rank_meta(rank)
    levels_total = RANK_LEVELS[rank]

    if args.practice:
        level = args.level if args.level is not None else 1
        if level < 1 or level > levels_total:
            raise ExamError(f"Niveau invalide : {level} (1 à {levels_total} pour le rank {rank}).")
        if args.exercise:
            subject = get_subject(args.exercise, rank)
            if args.level is not None and int(subject["level"]) != args.level:
                raise ExamError(
                    f"{args.exercise} est un exercice de niveau "
                    f"{subject['level']}, pas {args.level}."
                )
            level = int(subject["level"])
        seed = args.seed if args.seed is not None else random.SystemRandom().randrange(1, 10**9)
        state = create_session(
            "practice", rank, level, args.exercise, 0, seed, args.force
        )
    else:
        if args.time < 1:
            raise ExamError("La durée doit être d'au moins 1 minute.")
        seed = args.seed if args.seed is not None else random.SystemRandom().randrange(1, 10**9)
        state = create_session("exam", rank, 1, None, args.time, seed, args.force)

    print_banner()
    print_status(state)
    print_subject(get_subject(state["current"], rank), rank=rank)
    print(col("Tape `grademe` pour tester ton rendu.", DIM))
    print()

    if not args.no_shell and sys.stdin.isatty():
        return shell()
    return 0


def cmd_grademe(args: argparse.Namespace) -> int:
    state = require_session()
    ok = grade_current(state)
    return 0 if ok else 1


def cmd_status(args: argparse.Namespace) -> int:
    state = require_session()
    print_banner()
    print_status(state)
    if state.get("passed"):
        print_passed(state)
    elif state.get("failed"):
        print_timeout(state)
    elif state.get("aborted"):
        print(col("Session abandonnée. ./exam42 start --force pour recommencer.", YELLOW))
    return 0


def cmd_subject(args: argparse.Namespace) -> int:
    state = require_session()
    rank = int(state.get("rank", 2))
    print_subject(get_subject(state["current"], rank), raw=args.raw, rank=rank)
    return 0


def cmd_ranks(args: argparse.Namespace) -> int:
    print_ranks()
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    if args.rank is not None:
        rank = args.rank
        rank_meta(rank)
    else:
        state = read_state()
        rank = int(state.get("rank", 2)) if state else 2
    level = args.level
    levels_total = RANK_LEVELS[rank]
    if level is not None and (level < 1 or level > levels_total):
        raise ExamError(f"Niveau invalide : {level} (1 à {levels_total} pour le rank {rank}).")
    print_list(level, rank)
    return 0


def cmd_show(args: argparse.Namespace) -> int:
    name = args.name
    if args.rank is not None:
        rank = args.rank
        rank_meta(rank)
        if name not in RANK_BY_NAME[rank]:
            close = difflib.get_close_matches(
                name, RANK_BY_NAME[rank].keys(), n=3, cutoff=0.4
            )
            hint = f"\nPeut-être : {', '.join(close)}" if close else ""
            raise ExamError(f"Exercice inconnu dans le rank {rank} : {name}{hint}")
    else:
        matches = [r for r in sorted(RANKS) if name in RANK_BY_NAME[r]]
        if not matches:
            all_names = [n for r in RANKS for n in RANK_BY_NAME[r]]
            close = difflib.get_close_matches(name, all_names, n=3, cutoff=0.4)
            hint = f"\nPeut-être : {', '.join(close)}" if close else ""
            raise ExamError(f"Exercice inconnu : {name}{hint}")
        if len(matches) > 1:
            raise ExamError(
                f"{name} existe dans plusieurs ranks ({', '.join(map(str, matches))}). "
                "Précise avec --rank."
            )
        rank = matches[0]
    print()
    print_subject(get_subject(name, rank), rank=rank)
    return 0


def cmd_new(args: argparse.Namespace) -> int:
    state = require_session()
    if state.get("mode") != "practice":
        raise ExamError("`new` est réservé au mode entraînement.")
    rank = int(state.get("rank", 2))
    levels_total = int(state.get("levels_total", RANK_LEVELS[rank]))
    level = args.level if args.level is not None else state["current_level"]
    if level < 1 or level > levels_total:
        raise ExamError(f"Niveau invalide : {level} (1 à {levels_total} pour le rank {rank}).")

    state["pick_count"] = state.get("pick_count", 0) + 1
    name = pick_exercise(rank, level, state["seed"], state["pick_count"], state["current"])
    state["current"] = name
    state["current_level"] = level
    state["practice_passed"] = False
    write_state(state)
    materialize(state)
    print()
    print(col(f"Nouvel exercice : {name} (niveau {level})", BOLD + CYAN))
    print(f"Fichier à rendre : session/rendu/{name}/"
          f"{expected_files(get_subject(name, rank), rank)}")
    print()
    print_subject(get_subject(name, rank), rank=rank)
    return 0


def cmd_abort(args: argparse.Namespace) -> int:
    state = require_session()
    if is_over(state):
        print("La session est déjà terminée.")
        return 0
    if not args.force and sys.stdin.isatty():
        answer = input("Abandonner la session ? Les fichiers sont conservés. [o/N] ")
        if answer.strip().lower() not in ("o", "oui", "y", "yes"):
            print("Abandon annulé.")
            return 0
    state["aborted"] = True
    state["ended_at"] = now_iso()
    state["end_reason"] = "aborted"
    write_state(state)
    print(col("Session abandonnée. Les fichiers restent dans session/rendu/<exercice>/.", YELLOW))
    return 0


def cmd_reset(args: argparse.Namespace) -> int:
    if not SESSION_DIR.exists():
        print("Aucune session à supprimer.")
        return 0
    if not args.force:
        raise ExamError(
            "`reset` archive la session courante. Relance avec --force."
        )
    dest = archive_session()
    print(f"Session archivée dans {display_path(dest)}")
    return 0


# ---------------------------------------------------------------------------
# Shell interactif
# ---------------------------------------------------------------------------

SHELL_HELP = """Commandes du shell :
  subject / sujet      afficher le sujet (français par défaut)
  subject --en         afficher l'original anglais
  grademe / test       tester le rendu
  status / etat        état et chrono
  list [niveau]        exercices du rank courant
  show <nom>           sujet d'un exercice
  new [niveau]         (entraînement) autre exercice
  abort                abandonner
  help                 cette aide
  quit / exit / Ctrl-D quitter (la session reste active)
"""


def shell() -> int:
    print()
    print(col("Shell exam42 — tape `help` pour l'aide, `quit` pour sortir.", DIM))
    print()
    while True:
        state = refresh_state(read_state())
        if not state:
            print("Aucune session. Utilise ./exam42 start.")
            return 0
        rank = int(state.get("rank", 2))
        levels_total = int(state.get("levels_total", RANK_LEVELS[rank]))
        prompt = (
            f"exam42 R{rank:02d} L{state['current_level']}/{levels_total} "
            f"{state['current']} > "
        )
        try:
            line = input(prompt)
        except (EOFError, KeyboardInterrupt):
            print()
            print("Session sauvegardée. Reprends avec ./exam42.")
            return 0
        parts = line.strip().split()
        if not parts:
            continue
        command = parts[0].lower()

        try:
            if command in ("quit", "exit", "q"):
                print("Session sauvegardée. Reprends avec ./exam42.")
                return 0
            if command in ("help", "h", "?"):
                print()
                print(SHELL_HELP)
            elif command in ("subject", "sujet", "s"):
                lang = "en" if len(parts) > 1 and parts[1] in ("--en", "en") else None
                print()
                print_subject(get_subject(state["current"], rank), lang=lang,
                              rank=rank)
            elif command in ("grademe", "grade", "test", "submit"):
                ok = grade_current(state)
                state = refresh_state(read_state())
                if ok and state and state.get("mode") == "exam" and not state.get("passed"):
                    print()
                    print_subject(get_subject(state["current"], rank), rank=rank)
            elif command in ("status", "etat", "état", "st"):
                print()
                print_status(state)
            elif command == "list":
                level = None
                if len(parts) > 1:
                    try:
                        level = int(parts[1])
                    except ValueError:
                        raise ExamError("Usage : list [niveau]")
                print_list(level, rank)
            elif command == "show":
                if len(parts) < 2:
                    raise ExamError("Usage : show <nom_exercice> [--en]")
                if parts[1] not in RANK_BY_NAME[rank]:
                    close = difflib.get_close_matches(
                        parts[1], RANK_BY_NAME[rank].keys(), n=3, cutoff=0.4
                    )
                    hint = f" Peut-être : {', '.join(close)}" if close else ""
                    raise ExamError(f"Exercice inconnu : {parts[1]}.{hint}")
                lang = "en" if "--en" in parts[2:] else None
                print()
                print_subject(get_subject(parts[1], rank), lang=lang, rank=rank)
            elif command == "new":
                level = None
                if len(parts) > 1:
                    try:
                        level = int(parts[1])
                    except ValueError:
                        raise ExamError("Usage : new [niveau]")
                cmd_new(argparse.Namespace(level=level))
            elif command in ("abort", "stop"):
                cmd_abort(argparse.Namespace(force=False))
            elif command == "clear":
                print("\033[H\033[2J", end="")
            else:
                print(f"Commande inconnue : {command}. Tape `help`.")
        except ExamError as exc:
            print(col(str(exc), RED))
        except KeyboardInterrupt:
            print()
        print()


# ---------------------------------------------------------------------------
# Entrée principale
# ---------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="exam42",
        description="Simulateur des examens du nouveau tronc commun (ranks 02 à 06).",
    )
    parser.add_argument("--version", action="version", version=f"exam42 {VERSION}")
    parser.add_argument("--fr", action="store_true",
                        help="sujets en français (défaut)")
    parser.add_argument("--en", action="store_true",
                        help="sujets dans l'original anglais")
    parser.add_argument("--lang", choices=["fr", "en"], default=None,
                        help="langue des sujets")
    parser.add_argument("--no-color", action="store_true",
                        help="désactiver les couleurs")
    sub = parser.add_subparsers(dest="command")

    start = sub.add_parser("start", help="démarrer une session")
    start.add_argument("--time", type=int, default=DEFAULT_TIME,
                       help=f"durée en minutes (défaut {DEFAULT_TIME})")
    start.add_argument("--seed", type=int, default=None,
                       help="graine pour des exercices reproductibles")
    start.add_argument("--force", action="store_true",
                       help="archiver la session existante")
    start.add_argument("--no-shell", action="store_true",
                       help="ne pas entrer dans le shell interactif")
    start.add_argument("--rank", type=int, default=None,
                       help="rank à lancer (2 à 6) ; menu interactif sinon")
    start.add_argument("--practice", action="store_true",
                       help="mode entraînement sans chrono")
    start.add_argument("--level", type=int, default=None,
                       help="niveau de départ (mode --practice)")
    start.add_argument("--exercise", default=None,
                       help="exercice imposé (mode --practice)")
    start.set_defaults(func=cmd_start)

    grademe = sub.add_parser("grademe", aliases=["grade"],
                             help="compiler et tester l'exercice courant")
    grademe.set_defaults(func=cmd_grademe)

    status = sub.add_parser("status", help="état de la session")
    status.set_defaults(func=cmd_status)

    subject = sub.add_parser("subject", help="afficher le sujet courant")
    subject.add_argument("--raw", action="store_true",
                         help="afficher le fichier session/subject.txt")
    subject.set_defaults(func=cmd_subject)

    listing = sub.add_parser("list", help="lister les exercices par niveau")
    listing.add_argument("level", nargs="?", type=int, default=None,
                         help="niveau (dépend du rank)")
    listing.add_argument("--rank", type=int, default=None,
                         help="rank 2 à 6 (défaut : session courante ou 2)")
    listing.set_defaults(func=cmd_list)

    show = sub.add_parser("show", help="afficher un exercice précis")
    show.add_argument("name", help="nom de l'exercice")
    show.add_argument("--rank", type=int, default=None,
                      help="rank 2 à 6 (recherche dans tous les ranks sinon)")
    show.set_defaults(func=cmd_show)

    ranks = sub.add_parser("ranks", help="lister les ranks disponibles")
    ranks.set_defaults(func=cmd_ranks)

    new = sub.add_parser("new", help="(entraînement) autre exercice")
    new.add_argument("level", nargs="?", type=int, default=None,
                     help="niveau 1 à 4")
    new.set_defaults(func=cmd_new)

    abort = sub.add_parser("abort", help="abandonner la session")
    abort.add_argument("--force", action="store_true", help="sans confirmation")
    abort.set_defaults(func=cmd_abort)

    reset = sub.add_parser("reset", help="archiver la session courante")
    reset.add_argument("--force", action="store_true", help="confirmer")
    reset.set_defaults(func=cmd_reset)

    return parser


def main(argv: list[str] | None = None) -> int:
    global USE_COLOR, SUBJECT_LANG
    raw_args = list(sys.argv[1:] if argv is None else argv)
    cleaned = []
    i = 0
    while i < len(raw_args):
        arg = raw_args[i]
        if arg == "--no-color":
            USE_COLOR = False
        elif arg == "--en":
            SUBJECT_LANG = "en"
        elif arg == "--fr":
            SUBJECT_LANG = "fr"
        elif arg == "--lang" and i + 1 < len(raw_args):
            value = raw_args[i + 1]
            if value not in ("fr", "en"):
                print(col("Langue invalide : choisis fr ou en.", RED), file=sys.stderr)
                return 2
            SUBJECT_LANG = value
            i += 1
        else:
            cleaned.append(arg)
        i += 1
    raw_args = cleaned

    parser = build_parser()
    args = parser.parse_args(raw_args)

    if not getattr(args, "command", None):
        state = refresh_state(read_state())
        if state and sys.stdin.isatty():
            print_banner()
            print_status(state)
            return shell()
        if state:
            print_banner()
            print_status(state)
            return 0
        print_banner()
        print_help()
        print_ranks()
        return 0

    try:
        return args.func(args)
    except ExamError as exc:
        print(col(str(exc), RED), file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print()
        return 130


if __name__ == "__main__":
    sys.exit(main())
