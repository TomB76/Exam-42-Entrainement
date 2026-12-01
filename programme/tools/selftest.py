#!/usr/bin/env python3
"""
Auto-test du simulateur : dépose chaque solution de référence et vérifie
que `grademe` la valide, pour tous les ranks. N'utilise pas la session
réelle (dossier temporaire).

Usage :
    python3 programme/tools/selftest.py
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

PY_REFS = BASE / "tests" / "python_refs"


def copy_reference(rank: int, subject: dict, work: Path) -> None:
    if rank == 2:
        spec = exam42.SPECS[subject["name"]]
        for filename in spec.get("files", []):
            shutil.copyfile(exam42.REFS_DIR / filename, work / filename)
        for header in spec.get("headers", []):
            shutil.copyfile(exam42.HEADERS_DIR / header, work / header)
        return
    source = PY_REFS / f"rank{rank:02d}" / subject["file"]
    shutil.copyfile(source, work / subject["file"])


def run_grade(state: dict) -> tuple[bool, str]:
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer), contextlib.redirect_stderr(buffer):
        ok = exam42.grade_current(state)
    return ok, buffer.getvalue()


def main() -> int:
    failures = []
    total_exercises = 0
    with tempfile.TemporaryDirectory(prefix="exam42-selftest-") as tmp:
        tmp_path = Path(tmp)
        session = tmp_path / "session"
        exam42.SESSION_DIR = session
        exam42.STATE_FILE = session / "state.json"
        exam42.RENDU_ROOT = session / "rendu"
        exam42.BUILD_DIR = session / ".exam" / "build"
        exam42.ARCHIVE_DIR = tmp_path / "archive"
        exam42.USE_COLOR = False

        for rank in sorted(exam42.RANKS):
            subjects = exam42.RANK_SUBJECTS[rank]
            total_exercises += len(subjects)
            print(f"\n=== RANK {rank:02d} — {len(subjects)} exercices ===")
            for index, subject in enumerate(subjects, 1):
                name = subject["name"]
                if session.exists():
                    shutil.rmtree(session)
                state = exam42.create_session(
                    "practice", rank, int(subject["level"]), name, 0, 1, False
                )
                copy_reference(rank, subject, exam42.work_dir(state))
                ok, log = run_grade(state)
                print(f"{index:02d}/{len(subjects)}  {name:<30} {'OK' if ok else 'FAIL'}")
                if not ok:
                    failures.append((f"rank{rank:02d}-{name}", log))

            # --- Examen complet du rank, dossiers conservés ---
            if session.exists():
                shutil.rmtree(session)
            levels_total = exam42.RANK_LEVELS[rank]
            state = exam42.create_session(
                "exam", rank, 1, None, 30, 4000 + rank, False
            )
            exam_ok = True
            for level in range(1, levels_total + 1):
                name = state["current"]
                subject = exam42.get_subject(name, rank)
                copy_reference(rank, subject, exam42.work_dir(state))
                ok, log = run_grade(state)
                print(f"examen  niveau {level}/{levels_total}  {name:<28} "
                      f"{'OK' if ok else 'FAIL'}")
                if not ok:
                    exam_ok = False
                    failures.append((f"rank{rank:02d}-examen-niveau-{level}", log))
                    break
                if level < levels_total and state.get("current_level") != level + 1:
                    exam_ok = False
                    failures.append(
                        (f"rank{rank:02d}-examen-niveau-{level}",
                         "pas de passage au niveau suivant")
                    )
                    break
            if exam_ok and not state.get("passed"):
                failures.append((f"rank{rank:02d}-examen-final",
                                 "l'examen n'est pas marqué réussi"))
            if exam_ok:
                folders = sorted(
                    path.name for path in (session / "rendu").iterdir()
                    if path.is_dir()
                )
                print("examen  dossiers conservés   ", ", ".join(folders))
                if len(folders) != levels_total:
                    failures.append(
                        (f"rank{rank:02d}-examen-dossiers",
                         f"attendu {levels_total} dossiers, trouvé {len(folders)}")
                    )

    print()
    if failures:
        print(f"{len(failures)} échec(s) :")
        for name, log in failures:
            print("=" * 60)
            print(name)
            print(log[-3000:])
        return 1
    print(f"Auto-test réussi : {total_exercises} exercices validés "
          f"sur {len(exam42.RANKS)} ranks.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
