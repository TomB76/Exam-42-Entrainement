#!/usr/bin/env python3
"""
exam42 — Simulateur de l'examen Rank 02 de 42 (C).

Le programme reproduit le déroulé de l'exam shell :
  - 4 niveaux, un exercice aléatoire par niveau ;
  - une session chronométrée (4 h par défaut) ;
  - une commande `grademe` qui compile et teste le rendu ;
  - passage au niveau suivant uniquement si les tests passent.

Les sujets et exemples proviennent de https://rank02.42exam.net/.
Les tests sont locaux et cachés dans tests/.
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

VERSION = "1.2.0"
DEFAULT_TIME = 240  # minutes
MAX_LEVEL = 4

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


SUBJECTS = load_subjects()
SUBJECT_BY_NAME = {s["name"]: s for s in SUBJECTS}
SPECS = load_specs()
SIGNATURE_OVERRIDES = load_json(BASE / "data" / "signatures.json")
TRANSLATIONS_FR = load_json(BASE / "data" / "translations_fr.json")
SUBJECT_LANG = "fr"


def subjects_for_level(level: int) -> list[dict]:
    return [s for s in SUBJECTS if int(s["level"]) == level]


def get_subject(name: str) -> dict:
    try:
        return SUBJECT_BY_NAME[name]
    except KeyError:
        raise ExamError(f"Exercice inconnu : {name}")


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


def clean_subject(subject: dict, lang: str | None = None) -> str:
    lang = lang or SUBJECT_LANG
    if lang == "fr":
        text = TRANSLATIONS_FR.get(subject["name"], "").strip()
        if not text:
            text = subject["description"]["en"].strip()
    else:
        text = subject["description"]["en"].strip()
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


def subject_text(subject: dict, lang: str | None = None) -> str:
    return clean_subject(subject, lang)


def format_signature(subject: dict) -> str:
    sig = SIGNATURE_OVERRIDES.get(
        subject["name"], subject.get("signature", "")
    )
    sig = " ".join(sig.split())
    return sig if sig else "(voir le sujet)"


def expected_files(subject: dict) -> str:
    """Nom de fichier propre, y compris pour les sujets de type *.c."""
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


def pick_exercise(level: int, seed: int, salt: int, exclude: str | None = None) -> str:
    pool = [s["name"] for s in subjects_for_level(level)]
    if not pool:
        raise ExamError(f"Aucun exercice au niveau {level}.")
    rng = random.Random(f"{seed}:{level}:{salt}")
    name = rng.choice(pool)
    if exclude and len(pool) > 1 and name == exclude:
        name = pool[(pool.index(name) + 1) % len(pool)]
    return name


def c_template(subject: dict) -> str:
    return (
        "/*\n"
        f"** EXAM RANK 02 — {subject['name']} — niveau {subject['level']}\n"
        f"** Fichier attendu : {expected_files(subject)}\n"
        f"** Fonctions autorisées : {allowed_functions(subject)}\n"
        "** Sujet complet : session/subject.txt\n"
        "*/\n"
    )


def materialize(state: dict, reset_rendu: bool = False) -> None:
    subject = get_subject(state["current"])
    spec = get_spec(state["current"])
    work = work_dir(state)

    if reset_rendu and work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True, exist_ok=True)

    fr_content = subject_text(subject, "fr") + "\n"
    en_content = subject_text(subject, "en") + "\n"
    selected = en_content if SUBJECT_LANG == "en" else fr_content
    (SESSION_DIR / "subject.txt").write_text(selected, encoding="utf-8")
    (SESSION_DIR / "subject.fr.txt").write_text(fr_content, encoding="utf-8")
    (SESSION_DIR / "subject.en.txt").write_text(en_content, encoding="utf-8")
    (work / "subject.txt").write_text(selected, encoding="utf-8")
    (work / "subject.fr.txt").write_text(fr_content, encoding="utf-8")
    (work / "subject.en.txt").write_text(en_content, encoding="utf-8")

    # Fichiers attendus, dans le dossier de l'exercice.
    for filename in spec.get("files", []):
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

    readme = SESSION_DIR / "LISEZMOI.txt"
    readme.write_text(
        "SESSION EXAM RANK 02\n"
        "====================\n\n"
        "Chaque exercice a son propre dossier :\n"
        "  session/rendu/<exercice>/<fichier>.c\n"
        "Les dossiers des exercices précédents sont conservés.\n\n"
        "Commandes :\n"
        "  ./exam42 subject        afficher le sujet courant\n"
        "  ./exam42 grademe        compiler et tester le rendu\n"
        "  ./exam42 status         état de la session et chrono\n"
        "  ./exam42 list           tous les exercices par niveau\n"
        "  ./exam42 show <nom>     sujet d'un exercice précis\n"
        "  ./exam42 new            (entraînement) autre exercice\n"
        "  ./exam42 abort          abandonner l'examen\n\n"
        "Dossier courant : session/rendu/" + state["current"] + "/\n"
        "Sujet courant   : session/subject.txt\n",
        encoding="utf-8",
    )


def create_session(
    mode: str,
    level: int,
    exercise: str | None,
    duration: int,
    seed: int,
    force: bool,
) -> dict:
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
        subject = get_subject(exercise)
        level = int(subject["level"])
        name = exercise
    else:
        name = pick_exercise(level, seed, 0)

    started = time.time()
    state = {
        "version": 1,
        "mode": mode,
        "created_at": now_iso(),
        "started_at": started,
        "deadline": started + duration * 60 if mode == "exam" else None,
        "duration_min": duration if mode == "exam" else None,
        "seed": seed,
        "levels_total": MAX_LEVEL,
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
    return f"{state['current']} (niveau {state['current_level']}/{MAX_LEVEL})"


def print_banner() -> None:
    print()
    print(col("  42 EXAM  ·  RANK 02  ·  C", BOLD + CYAN))
    print(col("  Simulateur d'examen — sujets de rank02.42exam.net", DIM))
    print()


def print_status(state: dict) -> None:
    subject = get_subject(state["current"])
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
    val_txt = f"{len(validated)}/{MAX_LEVEL}"
    if validated:
        val_txt += " — " + ", ".join(c["name"] for c in validated)

    print(col("┌─ SESSION ─────────────────────────────────────────────", BOLD))
    print(f"│ Mode          : {mode}")
    print(f"│ État          : {etat}")
    print(f"│ Niveau        : {state['current_level']}/{MAX_LEVEL}")
    print(f"│ Exercice      : {col(subject['name'], BOLD + CYAN)}  "
          f"[{subject['difficulty']}]")
    print(f"│ Fichier       : session/rendu/{subject['name']}/{expected_files(subject)}")
    print(f"│ Temps restant : {col(temps, BOLD)}")
    print(f"│ Validés       : {val_txt}")
    print(f"│ Tentatives    : {state.get('attempts', {}).get(subject['name'], 0)}")
    print(col("└───────────────────────────────────────────────────────", BOLD))
    print()


def print_subject(subject: dict, raw: bool = False,
                  lang: str | None = None) -> None:
    lang = lang or SUBJECT_LANG
    if raw:
        filename = "subject.en.txt" if lang == "en" else "subject.fr.txt"
        path = SESSION_DIR / filename
        if not path.exists():
            path = SESSION_DIR / "subject.txt"
        if path.exists() and path.read_text(encoding="utf-8").strip():
            print(path.read_text(encoding="utf-8"))
            return
    print(col(f"═══ {subject['name']}  ·  niveau {subject['level']}  ·  "
              f"{subject['difficulty']} ═══", BOLD + CYAN))
    print(col(f"Fichier attendu : {expected_files(subject)}", DIM))
    print(col(f"Fonctions autorisées : {allowed_functions(subject)}", DIM))
    print()
    print(subject_text(subject, lang))
    print()
    if lang == "fr" and subject["name"] in TRANSLATIONS_FR:
        print(col("Traduction française — original anglais : ajoute --en", DIM))
        print()


def print_list(level: int | None = None) -> None:
    print()
    print(col(f"RANK 02 — {len(SUBJECTS)} exercices C", BOLD + CYAN))
    print()
    levels = [level] if level else [1, 2, 3, 4]
    state = read_state()
    current = state.get("current") if state else None
    for lvl in levels:
        items = subjects_for_level(lvl)
        if not items:
            continue
        print(col(f"NIVEAU {lvl} — {len(items)} exercices", BOLD + LEVEL_COLORS[lvl]))
        for s in items:
            name = s["name"]
            marker = col("  ← courant", YELLOW) if current == name else ""
            sig = format_signature(s)
            if len(sig) > 46:
                sig = sig[:43] + "..."
            print(
                f"  [{s['id']:02d}] {name:<24} {expected_files(s):<22} {s['difficulty']:<7} {sig}{marker}"
            )
        print()


def print_help() -> None:
    print(
        f"""Commandes :

  ./exam42 start [options]       démarrer un examen chronométré
      --time <minutes>           durée (défaut : {DEFAULT_TIME} min)
      --seed <nombre>            exercices reproductibles
      --force                    archiver la session existante
      --no-shell                 ne pas entrer dans le shell interactif

  ./exam42 start --practice [--level N] [--exercise nom]
                                 mode entraînement, sans chrono

  ./exam42 grademe               compiler et tester l'exercice courant
  ./exam42 status                état, niveau, temps restant
  ./exam42 subject               afficher le sujet courant
  ./exam42 list [niveau]         tous les exercices, par niveau
  ./exam42 show <nom>            sujet complet d'un exercice
  ./exam42 new [niveau]          (entraînement) tirer un autre exercice
  ./exam42 abort --force         abandonner la session
  ./exam42 reset --force         archiver la session dans archive/

  ./exam42                       shell interactif si une session existe

Déroulé : 4 niveaux, 1 exercice par niveau, 4 h par défaut.
Un niveau n'est validé que si TOUS les tests passent.

Langue : sujets en français par défaut ; `--en` pour l'original anglais,
`--fr` pour revenir au français.
"""
    )


def print_passed(state: dict) -> None:
    used = int(time.time() - state["started_at"])
    width = 54
    lines = [
        "EXAM RANK 02 — RÉUSSI !",
        f"4/4 niveaux validés en {fmt_duration(used)}",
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
    print()
    print(col("Temps écoulé — examen terminé.", RED + BOLD))
    print(f"Niveaux validés : {len(state.get('completed', []))}/{MAX_LEVEL}")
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
    subject = get_subject(state["current"])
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
        if level >= state.get("levels_total", MAX_LEVEL):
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
            next_level, state["seed"], state["pick_count"], exclude=None
        )
        state["current_level"] = next_level
        state["current"] = next_name
        state["practice_passed"] = False
        write_state(state)
        materialize(state)
        print()
        print(col(f"✅ {subject['name']} validé — niveau {level}/{MAX_LEVEL}.", GREEN + BOLD))
        print(f"Nouvel exercice : {col(next_name, BOLD + CYAN)} "
              f"(niveau {next_level}/{MAX_LEVEL})")
        print(f"Fichier à rendre : session/rendu/{next_name}/"
              f"{expected_files(get_subject(next_name))}")
        print("Tape `subject` pour afficher le sujet, puis `grademe` pour tester.")
        print()
        return

    write_state(state)
    print()
    print(col(f"✅ {subject['name']} validé (entraînement).", GREEN + BOLD))
    print("Tape `new` pour tirer un autre exercice du même niveau.")
    print()


def grade_current(state: dict) -> bool:
    subject = get_subject(state["current"])
    spec = get_spec(state["current"])
    name = state["current"]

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
    print(col(f"═══ GRADEME — {name} (niveau {state['current_level']}/{MAX_LEVEL}) ═══",
              BOLD + CYAN))
    print()

    if state.get("mode") == "exam" and remaining_seconds(state) == 0:
        state["failed"] = True
        state["ended_at"] = now_iso()
        state["end_reason"] = "timeout"
        write_state(state)
        print_timeout(state)
        return False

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

def cmd_start(args: argparse.Namespace) -> int:
    if not args.practice and (args.level is not None or args.exercise):
        raise ExamError("--level et --exercise sont réservés au mode --practice.")
    if args.practice and args.time != DEFAULT_TIME:
        raise ExamError("--time n'a pas de sens en mode --practice.")

    if args.practice:
        level = args.level if args.level is not None else 1
        if level < 1 or level > MAX_LEVEL:
            raise ExamError(f"Niveau invalide : {level} (1 à {MAX_LEVEL}).")
        if args.exercise:
            subject = get_subject(args.exercise)
            if args.level is not None and int(subject["level"]) != args.level:
                raise ExamError(
                    f"{args.exercise} est un exercice de niveau "
                    f"{subject['level']}, pas {args.level}."
                )
            level = int(subject["level"])
        seed = args.seed if args.seed is not None else random.SystemRandom().randrange(1, 10**9)
        state = create_session(
            "practice", level, args.exercise, 0, seed, args.force
        )
    else:
        if args.time < 1:
            raise ExamError("La durée doit être d'au moins 1 minute.")
        seed = args.seed if args.seed is not None else random.SystemRandom().randrange(1, 10**9)
        state = create_session("exam", 1, None, args.time, seed, args.force)

    print_banner()
    print_status(state)
    print_subject(get_subject(state["current"]))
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
    print_subject(get_subject(state["current"]), raw=args.raw)
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    level = args.level
    if level is not None and (level < 1 or level > MAX_LEVEL):
        raise ExamError(f"Niveau invalide : {level} (1 à {MAX_LEVEL}).")
    print_list(level)
    return 0


def cmd_show(args: argparse.Namespace) -> int:
    name = args.name
    if name not in SUBJECT_BY_NAME:
        close = difflib.get_close_matches(name, SUBJECT_BY_NAME.keys(), n=3, cutoff=0.4)
        hint = f"\nPeut-être : {', '.join(close)}" if close else ""
        raise ExamError(f"Exercice inconnu : {name}{hint}")
    print()
    print_subject(get_subject(name))
    return 0


def cmd_new(args: argparse.Namespace) -> int:
    state = require_session()
    if state.get("mode") != "practice":
        raise ExamError("`new` est réservé au mode entraînement.")
    level = args.level if args.level is not None else state["current_level"]
    if level < 1 or level > MAX_LEVEL:
        raise ExamError(f"Niveau invalide : {level} (1 à {MAX_LEVEL}).")

    state["pick_count"] = state.get("pick_count", 0) + 1
    name = pick_exercise(level, state["seed"], state["pick_count"], state["current"])
    state["current"] = name
    state["current_level"] = level
    state["practice_passed"] = False
    write_state(state)
    materialize(state)
    print()
    print(col(f"Nouvel exercice : {name} (niveau {level})", BOLD + CYAN))
    print(f"Fichier à rendre : session/rendu/{name}/"
          f"{expected_files(get_subject(name))}")
    print()
    print_subject(get_subject(name))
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
  grademe / test       compiler et tester le rendu
  status / etat        état et chrono
  list [niveau]        exercices par niveau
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
        prompt = (
            f"exam42 L{state['current_level']}/{MAX_LEVEL} "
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
                print_subject(get_subject(state["current"]), lang=lang)
            elif command in ("grademe", "grade", "test", "submit"):
                ok = grade_current(state)
                state = refresh_state(read_state())
                if ok and state and state.get("mode") == "exam" and not state.get("passed"):
                    print()
                    print_subject(get_subject(state["current"]))
            elif command in ("status", "etat", "état", "st"):
                print()
                print_status(state)
            elif command == "list":
                level = None
                if len(parts) > 1:
                    try:
                        level = int(parts[1])
                    except ValueError:
                        raise ExamError("Usage : list [1-4]")
                print_list(level)
            elif command == "show":
                if len(parts) < 2:
                    raise ExamError("Usage : show <nom_exercice> [--en]")
                if parts[1] not in SUBJECT_BY_NAME:
                    close = difflib.get_close_matches(
                        parts[1], SUBJECT_BY_NAME.keys(), n=3, cutoff=0.4
                    )
                    hint = f" Peut-être : {', '.join(close)}" if close else ""
                    raise ExamError(f"Exercice inconnu : {parts[1]}.{hint}")
                lang = "en" if "--en" in parts[2:] else None
                print()
                print_subject(get_subject(parts[1]), lang=lang)
            elif command == "new":
                level = None
                if len(parts) > 1:
                    try:
                        level = int(parts[1])
                    except ValueError:
                        raise ExamError("Usage : new [1-4]")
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
        description="Simulateur de l'examen Rank 02 de 42 (C).",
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
                         help="niveau 1 à 4")
    listing.set_defaults(func=cmd_list)

    show = sub.add_parser("show", help="afficher un exercice précis")
    show.add_argument("name", help="nom de l'exercice")
    show.set_defaults(func=cmd_show)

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
        print("Exercices disponibles :")
        for level in range(1, MAX_LEVEL + 1):
            print(f"  niveau {level} : {len(subjects_for_level(level))} exercices")
        print()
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
