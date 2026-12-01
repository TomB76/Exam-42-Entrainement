#!/usr/bin/env python3
"""
Auto-test du simulateur : dépose chaque solution de référence et vérifie
que `grademe` la valide. N'utilise pas la session réelle (dossier temporaire).

Usage :
    python3 tools/selftest.py
"""

from __future__ import annotations

import contextlib
import io
import shutil
import sys
import tempfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE))

import exam42  # noqa: E402


def main() -> int:
    failures = []
    with tempfile.TemporaryDirectory(prefix="exam42-selftest-") as tmp:
        tmp_path = Path(tmp)
        session = tmp_path / "session"
        exam42.SESSION_DIR = session
        exam42.STATE_FILE = session / "state.json"
        exam42.RENDU_ROOT = session / "rendu"
        exam42.BUILD_DIR = session / ".exam" / "build"
        exam42.ARCHIVE_DIR = tmp_path / "archive"
        exam42.USE_COLOR = False

        subjects = exam42.SUBJECTS
        for index, subject in enumerate(subjects, 1):
            name = subject["name"]
            if session.exists():
                shutil.rmtree(session)
            spec = exam42.SPECS[name]
            state = exam42.create_session(
                "practice", int(subject["level"]), name, 0, 1, False
            )
            work = exam42.work_dir(state)
            for filename in spec.get("files", []):
                shutil.copyfile(exam42.REFS_DIR / filename, work / filename)
            for header in spec.get("headers", []):
                shutil.copyfile(exam42.HEADERS_DIR / header, work / header)
            buffer = io.StringIO()
            with contextlib.redirect_stdout(buffer), contextlib.redirect_stderr(buffer):
                ok = exam42.grade_current(state)
            print(f"{index:02d}/{len(subjects)}  {name:<24} {'OK' if ok else 'FAIL'}")
            if not ok:
                failures.append((name, buffer.getvalue()))

        # --- Examen complet : 4 niveaux, dossiers conservés ---
        if session.exists():
            shutil.rmtree(session)
        state = exam42.create_session("exam", 1, None, 30, 4242, False)
        exam_ok = True
        for level in range(1, 5):
            name = state["current"]
            spec = exam42.SPECS[name]
            work = exam42.work_dir(state)
            for filename in spec.get("files", []):
                shutil.copyfile(exam42.REFS_DIR / filename, work / filename)
            for header in spec.get("headers", []):
                shutil.copyfile(exam42.HEADERS_DIR / header, work / header)
            buffer = io.StringIO()
            with contextlib.redirect_stdout(buffer), contextlib.redirect_stderr(buffer):
                ok = exam42.grade_current(state)
            print(f"examen  niveau {level}  {name:<24} {'OK' if ok else 'FAIL'}")
            if not ok:
                exam_ok = False
                failures.append((f"examen-niveau-{level}-{name}", buffer.getvalue()))
                break
            if state.get("current_level") != level + 1 and level < 4:
                exam_ok = False
                failures.append((f"examen-niveau-{level}", "pas de passage au niveau suivant"))
                break
        if exam_ok and not state.get("passed"):
            failures.append(("examen-final", "l'examen n'est pas marqué réussi"))
        if exam_ok:
            folders = sorted(p.name for p in (session / "rendu").iterdir() if p.is_dir())
            print("examen  dossiers conservés   ", ", ".join(folders))
            if len(folders) != 4:
                failures.append(("examen-dossiers", f"attendu 4 dossiers, trouvé {len(folders)}"))

    print()
    if failures:
        print(f"{len(failures)} échec(s) :")
        for name, log in failures:
            print("=" * 60)
            print(name)
            print(log[-3000:])
        return 1
    print(f"Auto-test réussi : {len(exam42.SUBJECTS)} exercices validés.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
