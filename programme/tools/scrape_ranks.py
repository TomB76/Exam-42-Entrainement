#!/usr/bin/env python3
"""Met à jour les données des ranks 02 à 06 depuis 42exam.net.

Le site expose chaque rank dans `https://rank0X.42exam.net/js/data.js`.
Node.js est utilisé pour évaluer le JavaScript, puis les données sont
nettoyées et écrites dans programme/data/rank0X.json.

Usage :
    python3 programme/tools/scrape_ranks.py
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
DATA = BASE / "data"
SRC = BASE / "src"
NODE_CONVERT = r"""
const fs = require('fs');
const vm = require('vm');
const ctx = {};
vm.createContext(ctx);
vm.runInContext(fs.readFileSync(process.argv[1], 'utf8'), ctx);
process.stdout.write(JSON.stringify(ctx.SUBJECTS));
"""
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/120.0 Safari/537.36 exam42/1.2"
    )
}


def fetch(rank: int) -> str:
    url = f"https://rank{rank:02d}.42exam.net/js/data.js"
    print(f"Téléchargement de {url} ...")
    request = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read().decode("utf-8")


def convert(raw: str, rank: int) -> list[dict]:
    node = shutil.which("node")
    if not node:
        raise RuntimeError("Node.js est requis pour convertir le JavaScript.")
    SRC.mkdir(parents=True, exist_ok=True)
    raw_path = SRC / f"rank{rank:02d}.js"
    raw_path.write_text(raw, encoding="utf-8")
    proc = subprocess.run(
        [node, "-e", NODE_CONVERT, str(raw_path)],
        capture_output=True,
        text=True,
    )
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr)
    return json.loads(proc.stdout)


def clean_subject(subject: dict, rank: int, translations: dict) -> dict:
    filename = subject["file"].rstrip(",").strip()
    if "*" in filename:
        filename = subject["name"] + ".c"
    item = {
        "id": subject["id"],
        "level": subject["level"],
        "difficulty": subject["difficulty"],
        "name": subject["name"],
        "file": filename,
        "signature": subject.get("signature", ""),
        "examples": subject.get("examples", []),
        "description": {
            "en": subject["description"]["en"],
            "fr": (
                translations.get(subject["name"])
                or subject["description"].get("fr")
                or subject["description"]["en"]
            ),
        },
    }
    if subject.get("forbidden"):
        item["forbidden"] = subject["forbidden"]
    if subject.get("unverified"):
        item["unverified"] = True
    return item


def main() -> int:
    DATA.mkdir(parents=True, exist_ok=True)
    translations_path = DATA / "translations_fr.json"
    translations = {}
    if translations_path.exists():
        translations = json.loads(translations_path.read_text(encoding="utf-8"))

    ranks_meta = {}
    titles = {
        2: ("Rank 02 — C", "c", 4),
        3: ("Rank 03 — Python", "python", 6),
        4: ("Rank 04 — Python", "python", 4),
        5: ("Rank 05 — Python", "python", 3),
        6: ("Rank 06 — Python", "python", 2),
    }
    for rank in range(2, 7):
        try:
            raw = fetch(rank)
        except Exception as exc:  # noqa: BLE001
            print(f"Rank {rank:02d} : téléchargement impossible ({exc})",
                  file=sys.stderr)
            return 1
        subjects = convert(raw, rank)
        cleaned = [clean_subject(s, rank, translations) for s in subjects]
        cleaned.sort(key=lambda item: item["id"])
        path = DATA / f"rank{rank:02d}.json"
        path.write_text(json.dumps(cleaned, indent=2, ensure_ascii=False) + "\n",
                        encoding="utf-8")
        title, language, levels = titles[rank]
        ranks_meta[str(rank)] = {
            "title": title,
            "short": title.split(" — ")[0],
            "language": language,
            "levels": levels,
            "data": path.name,
            **({"tests": "specs.json"} if rank == 2 else {}),
        }
        print(f"Rank {rank:02d} : {len(cleaned)} sujets — {path.name}")

    (DATA / "ranks.json").write_text(
        json.dumps(ranks_meta, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print("Metadata : data/ranks.json")

    specs_path = BASE / "tests" / "specs.json"
    if specs_path.exists():
        specs = json.loads(specs_path.read_text(encoding="utf-8"))
        rank2_names = {
            item["name"]
            for item in json.loads((DATA / "rank02.json").read_text())
        }
        missing = sorted(rank2_names - set(specs))
        if missing:
            print("\nRank 02 sans tests :")
            for name in missing:
                print("  -", name)
    return 0


if __name__ == "__main__":
    sys.exit(main())
