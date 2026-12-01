#!/usr/bin/env python3
"""Génère EXERCICES.md et exercises/level-N/*.md depuis data/rank02.json."""

import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
DATA = BASE / "data" / "rank02.json"
SIGNATURES = BASE / "data" / "signatures.json"
TRANSLATIONS = BASE / "data" / "translations_fr.json"
OUT = BASE / "exercises"
INDEX = BASE / "EXERCICES.md"

LEVEL_NAMES = {
    1: "Niveau 1 — bases",
    2: "Niveau 2 — chaînes et bits",
    3: "Niveau 3 — algorithmes",
    4: "Niveau 4 — listes et avancé",
}


def clean(text: str) -> str:
    text = text.strip()
    text = re.sub(r"^##\s*Subject\s*\n+", "", text, flags=re.IGNORECASE)
    text = re.sub(r"^```[a-zA-Z0-9_+-]*\s*\n", "", text)
    text = re.sub(r"\n```\s*$", "", text)
    return text.strip()


def allowed(text: str) -> str:
    m = re.search(r"Allowed functions[ \t]*:[ \t]*(.*)", text)
    if not m:
        return "—"
    value = m.group(1).strip()
    return value if value else "aucune"


def signature(subject: dict) -> str:
    overrides = json.loads(SIGNATURES.read_text(encoding="utf-8"))
    sig = overrides.get(subject["name"], subject.get("signature", ""))
    sig = " ".join(sig.split())
    return sig if sig else "(voir le sujet)"


def clean_file(subject: dict) -> str:
    name = subject["file"].rstrip(",")
    if "*" in name:
        return subject["name"] + ".c"
    return name


def slug(level: int, name: str) -> str:
    return f"exercises/level-{level}/{name}.md"


def write_exercise(subject: dict) -> None:
    level = int(subject["level"])
    directory = OUT / f"level-{level}"
    directory.mkdir(parents=True, exist_ok=True)
    english = clean(subject["description"]["en"])
    french = translations.get(subject["name"], "").strip() or english
    lines = [
        f"# {subject['name']}",
        "",
        f"- **Niveau** : {level}",
        f"- **Difficulté** : {subject['difficulty']}",
        f"- **Fichier attendu** : `{clean_file(subject)}`",
        f"- **Fonctions autorisées** : `{allowed(subject['description']['en'])}`",
        f"- **Prototype** : `{signature(subject)}`",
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

    examples = [
        e for e in subject.get("examples", [])
        if e.get("input") != "(no examples in subject)"
    ]
    if examples:
        lines += ["## Exemples", ""]
        for example in examples:
            lines.append("```console")
            lines.append(f"$> {example['input']}")
            output = example.get("output", "")
            if output:
                lines.append(output.replace("(newline only)", "(nouvelle ligne seulement)"))
            lines.append("```")
            lines.append("")

    lines += [
        "---",
        "",
        "[← Retour à la liste](../../EXERCICES.md)",
        "",
    ]
    (directory / f"{subject['name']}.md").write_text(
        "\n".join(lines), encoding="utf-8"
    )


translations = {}


def main() -> None:
    global translations
    subjects = json.loads(DATA.read_text(encoding="utf-8"))
    if TRANSLATIONS.exists():
        translations = json.loads(TRANSLATIONS.read_text(encoding="utf-8"))
    subjects.sort(key=lambda s: s["id"])
    OUT.mkdir(exist_ok=True)

    for subject in subjects:
        write_exercise(subject)

    by_level = {level: [] for level in range(1, 5)}
    for subject in subjects:
        by_level[int(subject["level"])].append(subject)

    index = [
        f"# Rank 02 — les {len(subjects)} exercices, classés par niveau",
        "",
        "Sujets C récupérés depuis [rank02.42exam.net](https://rank02.42exam.net/) "
        "(version du site : 2.2.0).",
        "",
        "Chaque fiche contient la traduction française du sujet, l'original anglais, "
        "le prototype et les exemples. Le simulateur `./exam42` utilise ces mêmes "
        "sujets avec des tests cachés.",
        "",
        "## Sommaire",
        "",
    ]
    for level in range(1, 5):
        index.append(
            f"- [{LEVEL_NAMES[level]}](#niveau-{level}) — "
            f"{len(by_level[level])} exercices"
        )
    index += ["", "---", ""]

    for level in range(1, 5):
        items = by_level[level]
        index += [
            f"## Niveau {level}",
            "",
            f"**{len(items)} exercices.** {LEVEL_NAMES[level].split('— ', 1)[1]}.",
            "",
            "| # | Exercice | Fichier | Difficulté | Prototype |",
            "|---|----------|---------|------------|-----------|",
        ]
        for s in items:
            sig = signature(s).replace("|", "\\|")
            index.append(
                f"| {s['id']:02d} | [{s['name']}]({slug(level, s['name'])}) "
                f"| `{clean_file(s)}` | {s['difficulty']} | `{sig}` |"
            )
        index += ["", "---", ""]

    index += [
        "## Utiliser le simulateur",
        "",
        "```bash",
        "./exam42 start              # examen complet, 4 h",
        "./exam42 start --practice --level 2",
        "./exam42 list               # cette liste, en terminal",
        "./exam42 show first_word    # sujet complet",
        "```",
        "",
        "> Ressource non officielle, sans affiliation avec 42.",
        "",
    ]
    INDEX.write_text("\n".join(index), encoding="utf-8")
    print(f"{len(subjects)} fiches générées dans {OUT}")
    print(f"Index : {INDEX}")


if __name__ == "__main__":
    main()
