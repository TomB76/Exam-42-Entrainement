#!/usr/bin/env python3
"""Génère les index et fiches Markdown pour tous les ranks (02 à 06)."""

import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
DATA = BASE / "data"
OUT = BASE / "exercises"
RANKS = json.loads((DATA / "ranks.json").read_text(encoding="utf-8"))
TRANSLATIONS = json.loads((DATA / "translations_fr.json").read_text(encoding="utf-8"))
SIGNATURES = json.loads((DATA / "signatures.json").read_text(encoding="utf-8"))

LEVEL_NAMES = {
    1: "bases",
    2: "chaînes et structures",
    3: "algorithmes",
    4: "avancé",
    5: "expert",
    6: "expert",
}


def clean(text: str) -> str:
    text = text.strip()
    text = re.sub(r"^##\s*Subject\s*\n+", "", text, flags=re.IGNORECASE)
    text = re.sub(r"^```[a-zA-Z0-9_+-]*\s*\n", "", text)
    text = re.sub(r"\n```\s*$", "", text)
    return text.strip()


def plural(count: int) -> str:
    return "exercice" if count == 1 else "exercices"


def language(rank: int) -> str:
    return "Python 3" if RANKS[str(rank)]["language"] == "python" else "C"


def code_lang(rank: int) -> str:
    return "python" if RANKS[str(rank)]["language"] == "python" else "c"


def signature(subject: dict, rank: int) -> str:
    if rank == 2:
        sig = SIGNATURES.get(subject["name"], subject.get("signature", ""))
    else:
        sig = subject.get("signature", "")
    if not sig:
        return "(voir le sujet)"
    if "\n" in sig:
        return "\n".join(line.rstrip() for line in sig.strip().splitlines())
    return " ".join(sig.split())


def one_line_signature(subject: dict, rank: int) -> str:
    first = signature(subject, rank).splitlines()[0]
    return first if len(first) <= 80 else first[:77] + "..."


def clean_file(subject: dict) -> str:
    name = subject["file"].rstrip(",")
    if "*" in name:
        return subject["name"] + ".c"
    return name


def constraints(subject: dict, rank: int) -> str:
    if rank == 2:
        text = subject["description"]["en"]
        match = re.search(r"Allowed functions[ \t]*:[ \t]*(.*)", text)
        value = match.group(1).strip() if match else ""
        return "Fonctions autorisées : " + (value or "aucune")
    parts = []
    if subject.get("forbidden"):
        parts.append("Fonctions interdites : " +
                     ", ".join(str(x) for x in subject["forbidden"]))
    if subject.get("unverified"):
        parts.append("Sujet non vérifié par la communauté")
    return " — ".join(parts) if parts else "Pas de contrainte particulière"


def examples_block(subject: dict, rank: int) -> list[str]:
    examples = [
        item for item in subject.get("examples", [])
        if item.get("input") != "(no examples in subject)"
    ]
    if not examples:
        return []
    lines = ["## Exemples", ""]
    prefix = ">>> " if rank != 2 else "$> "
    for example in examples:
        lines += ["```console", prefix + example["input"]]
        output = example.get("output", "")
        if output:
            lines.append(output.replace("(newline only)", "(nouvelle ligne seulement)"))
        lines += ["```", ""]
    return lines


def write_exercise(subject: dict, rank: int) -> None:
    level = int(subject["level"])
    if rank == 2:
        directory = OUT / f"level-{level}"
        back = "../../EXERCICES.md"
    else:
        directory = OUT / f"rank{rank:02d}" / f"level-{level}"
        back = f"../../../EXERCICES_RANK{rank:02d}.md"
    directory.mkdir(parents=True, exist_ok=True)

    english = clean(subject["description"]["en"])
    if rank == 2:
        french = TRANSLATIONS.get(subject["name"], "").strip() or english
    else:
        french = clean(subject["description"].get("fr") or english)
    sig = signature(subject, rank)

    lines = [
        f"# {subject['name']}",
        "",
        f"- **Rank** : {rank:02d}",
        f"- **Niveau** : {level}",
        f"- **Difficulté** : {subject['difficulty']}",
        f"- **Langage** : {language(rank)}",
        f"- **Fichier attendu** : `{clean_file(subject)}`",
        f"- **Contraintes** : {constraints(subject, rank)}",
        "",
        "## Prototype",
        "",
        f"```{code_lang(rank)}",
        sig,
        "```",
        "",
        "## Sujet (français)",
        "",
        "```text",
        french,
        "```",
        "",
        "<details>",
        "<summary>Sujet original (anglais)</summary>",
        "",
        "```text",
        english,
        "```",
        "",
        "</details>",
        "",
    ]
    lines += examples_block(subject, rank)
    lines += ["---", "", f"[← Retour à la liste]({back})", ""]

    (directory / f"{subject['name']}.md").write_text(
        "\n".join(lines), encoding="utf-8"
    )


def write_rank_index(rank: int, subjects: list[dict]) -> Path:
    if rank == 2:
        index_path = BASE / "EXERCICES.md"
        link_prefix = "exercises"
        source = "https://rank02.42exam.net/"
        note = ("Chaque fiche contient la traduction française du sujet, "
                "l'original anglais, le prototype et les exemples.")
    else:
        index_path = BASE / f"EXERCICES_RANK{rank:02d}.md"
        link_prefix = f"exercises/rank{rank:02d}"
        source = f"https://rank{rank:02d}.42exam.net/"
        note = ("Chaque fiche contient le sujet en français, l'original anglais, "
                "le prototype et les exemples.")
    levels_total = max(int(s["level"]) for s in subjects)
    meta = RANKS[str(rank)]

    index = [
        f"# {meta['title']} : les {len(subjects)} {plural(len(subjects))}, "
        "classés par niveau",
        "",
        f"Sujets récupérés depuis [{source}]({source}).",
        "",
        note + " Le simulateur `./exam42` utilise ces sujets pour l'examen.",
        "",
        "## Sommaire",
        "",
    ]
    for level in range(1, levels_total + 1):
        count = sum(1 for s in subjects if int(s["level"]) == level)
        index.append(f"- [Niveau {level}](#niveau-{level}) — {count} {plural(count)}")
    index += ["", "---", ""]

    for level in range(1, levels_total + 1):
        items = [s for s in subjects if int(s["level"]) == level]
        if not items:
            continue
        index += [
            f"## Niveau {level}",
            "",
            f"**{len(items)} {plural(len(items))}.** {LEVEL_NAMES.get(level, '')}.",
            "",
            "| # | Exercice | Fichier | Difficulté | Prototype |",
            "|---|----------|---------|------------|-----------|",
        ]
        for subject in items:
            link = f"{link_prefix}/level-{level}/{subject['name']}.md"
            sig = one_line_signature(subject, rank).replace("|", "\\|")
            index.append(
                f"| {subject['id']:02d} | [{subject['name']}]({link}) "
                f"| `{clean_file(subject)}` | {subject['difficulty']} | `{sig}` |"
            )
        index += ["", "---", ""]

    index += [
        "## Utiliser le simulateur",
        "",
        "```bash",
        f"./exam42 start --rank {rank}",
        f"./exam42 list --rank {rank}",
        f"./exam42 show <nom> --rank {rank}",
        "```",
        "",
        "[← Tous les ranks](RANKS.md)",
        "",
        "> Ressource non officielle, sans affiliation avec 42.",
        "",
    ]
    index_path.write_text("\n".join(index), encoding="utf-8")
    return index_path


def write_ranks_index(all_subjects: dict[int, list[dict]]) -> None:
    lines = [
        "# Les ranks du nouveau tronc commun",
        "",
        "Sujets collectés sur [42exam.net](https://42exam.net/) pour les exams "
        "Rank 02 à Rank 06.",
        "",
        "| Rank | Langage | Exercices | Niveaux | Index |",
        "|------|---------|-----------|---------|-------|",
    ]
    for rank in sorted(int(key) for key in RANKS):
        meta = RANKS[str(rank)]
        count = len(all_subjects[rank])
        levels = max(int(s["level"]) for s in all_subjects[rank])
        index_name = "EXERCICES.md" if rank == 2 else f"EXERCICES_RANK{rank:02d}.md"
        lines.append(
            f"| [{meta['title']}]({index_name}) | {language(rank)} | {count} "
            f"| {levels} | [`{index_name}`]({index_name}) |"
        )
    lines += [
        "",
        "## Lancer un exam",
        "",
        "```bash",
        "./exam42 ranks                 # liste les ranks",
        "./exam42 start                 # menu de choix du rank",
        "./exam42 start --rank 3        # Rank 03 directement",
        "./exam42 list --rank 4         # tous les sujets du Rank 04",
        "./exam42 show py_anagram --rank 3",
        "```",
        "",
        "Le nombre d'exercices à valider dépend du rank : 4 pour le Rank 02, "
        "6 pour le Rank 03, 4 pour le Rank 04, 3 pour le Rank 05 et 2 pour le "
        "Rank 06 (un par niveau).",
        "",
        "> Ressource non officielle, sans affiliation avec 42.",
        "",
    ]
    (BASE / "RANKS.md").write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    OUT.mkdir(exist_ok=True)
    all_subjects = {}
    for rank in sorted(int(key) for key in RANKS):
        data_path = DATA / RANKS[str(rank)]["data"]
        subjects = json.loads(data_path.read_text(encoding="utf-8"))
        subjects.sort(key=lambda item: item["id"])
        all_subjects[rank] = subjects
        for subject in subjects:
            write_exercise(subject, rank)
        index_path = write_rank_index(rank, subjects)
        print(f"Rank {rank:02d} : {len(subjects)} fiches — {index_path.name}")
    write_ranks_index(all_subjects)
    print(f"Index général : {BASE / 'RANKS.md'}")


if __name__ == "__main__":
    main()
