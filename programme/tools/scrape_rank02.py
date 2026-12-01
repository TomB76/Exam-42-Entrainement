#!/usr/bin/env python3
"""
Met à jour data/rank02.json depuis rank02.42exam.net.

Le site expose ses sujets dans js/data.js sous la forme `var SUBJECTS = [...]`.
Le fichier est du JavaScript (clés non quotées) : on utilise Node pour
l'évaluer, puis on ne conserve que les champs utiles au simulateur.

Usage :
    python3 tools/scrape_rank02.py
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
URL = "https://rank02.42exam.net/js/data.js"
RAW = BASE / "src" / "data.js"
OUT = BASE / "data" / "rank02.json"
SPECS = BASE / "tests" / "specs.json"

NODE_CONVERT = r"""
const fs = require('fs');
const vm = require('vm');
const ctx = {};
vm.createContext(ctx);
vm.runInContext(fs.readFileSync(process.argv[1], 'utf8'), ctx);
process.stdout.write(JSON.stringify(ctx.SUBJECTS));
"""


def main() -> int:
    node = shutil.which("node")
    if not node:
        print("Node.js est requis pour convertir js/data.js.", file=sys.stderr)
        return 1

    print(f"Téléchargement de {URL} ...")
    request = urllib.request.Request(
        URL,
        headers={
            "User-Agent": (
                "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
                "(KHTML, like Gecko) Chrome/120.0 Safari/537.36 exam42/1.0"
            )
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            raw = response.read().decode("utf-8")
    except Exception as exc:  # noqa: BLE001 - message lisible pour l'utilisateur
        print(f"Téléchargement impossible : {exc}", file=sys.stderr)
        return 1

    if "SUBJECTS" not in raw:
        print("Le fichier téléchargé ne contient pas SUBJECTS.", file=sys.stderr)
        return 1

    RAW.parent.mkdir(parents=True, exist_ok=True)
    RAW.write_text(raw, encoding="utf-8")

    proc = subprocess.run(
        [node, "-e", NODE_CONVERT, str(RAW)],
        capture_output=True,
        text=True,
    )
    if proc.returncode != 0:
        print("Conversion JavaScript impossible :", file=sys.stderr)
        print(proc.stderr, file=sys.stderr)
        return 1

    subjects = json.loads(proc.stdout)
    translations_path = BASE / "data" / "translations_fr.json"
    translations = {}
    if translations_path.exists():
        translations = json.loads(translations_path.read_text(encoding="utf-8"))
    cleaned = []
    for subject in subjects:
        expected = subject["file"].rstrip(",").strip()
        if "*" in expected:
            expected = subject["name"] + ".c"
        cleaned.append(
            {
                "id": subject["id"],
                "level": subject["level"],
                "difficulty": subject["difficulty"],
                "name": subject["name"],
                "file": expected,
                "signature": subject.get("signature", ""),
                "examples": subject.get("examples", []),
                "description": {
                    "en": subject["description"]["en"],
                    "fr": translations.get(
                        subject["name"],
                        subject["description"].get("fr", subject["description"]["en"]),
                    ),
                },
            }
        )

    cleaned.sort(key=lambda item: item["id"])
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(cleaned, indent=2, ensure_ascii=False) + "\n",
                   encoding="utf-8")

    counts = {}
    for subject in cleaned:
        counts[subject["level"]] = counts.get(subject["level"], 0) + 1
    print(f"{len(cleaned)} sujets écrits dans {OUT.relative_to(BASE)}")
    print("Par niveau : " + ", ".join(f"L{level}={count}"
                                      for level, count in sorted(counts.items())))

    if SPECS.exists():
        specs = json.loads(SPECS.read_text(encoding="utf-8"))
        names = {subject["name"] for subject in cleaned}
        missing = sorted(names - set(specs))
        stale = sorted(set(specs) - names)
        if missing:
            print("\nNouveaux sujets sans tests (à ajouter dans tests/) :")
            for name in missing:
                print(f"  - {name}")
        if stale:
            print("\nTests sans sujet correspondant :")
            for name in stale:
                print(f"  - {name}")
        missing_tr = sorted(names - set(translations))
        if missing_tr:
            print("\nSujets sans traduction française (fallback anglais) :")
            for name in missing_tr:
                print(f"  - {name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
