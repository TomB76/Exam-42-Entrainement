#!/usr/bin/env python3
"""Exécute les exemples d'un sujet Python contre un fichier de rendu.

Usage : runner.py <student.py> <examples.json>
Sortie : JSON sur stdout, code 0 si tous les exemples passent.
"""
import ast
import contextlib
import importlib.util
import io
import json
import sys
import traceback
from pathlib import Path


def load_student(path):
    spec = importlib.util.spec_from_file_location("student_solution", str(path))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def execute_example(source, namespace):
    tree = ast.parse(source, mode="exec")
    body = tree.body
    if body and isinstance(body[-1], ast.Expr):
        prefix = ast.Module(body=body[:-1], type_ignores=[])
        if prefix.body:
            exec(compile(prefix, "<example>", "exec"), namespace)
        expr = ast.Expression(body[-1].value)
        return eval(compile(expr, "<example>", "eval"), namespace)
    if body:
        exec(compile(tree, "<example>", "exec"), namespace)
    return None


def main():
    if len(sys.argv) != 3:
        print("usage: runner.py <student.py> <examples.json>", file=sys.stderr)
        return 2
    student = Path(sys.argv[1])
    examples = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
    result = {"ok": True, "cases": []}

    load_out = io.StringIO()
    load_err = io.StringIO()
    try:
        with contextlib.redirect_stdout(load_out), contextlib.redirect_stderr(load_err):
            module = load_student(student)
    except Exception:
        result["ok"] = False
        result["import_error"] = traceback.format_exc()
        result["load_stdout"] = load_out.getvalue()
        result["load_stderr"] = load_err.getvalue()
        print(json.dumps(result, ensure_ascii=False))
        return 2

    namespace = module.__dict__
    for index, example in enumerate(examples, 1):
        source = example.get("input", "")
        expected_source = example.get("output", "")
        captured_out = io.StringIO()
        captured_err = io.StringIO()
        case = {
            "index": index,
            "input": source,
            "expected_source": expected_source,
        }
        try:
            expected = ast.literal_eval(expected_source)
        except Exception as exc:
            case.update({
                "ok": False,
                "error": f"sortie attendue invalide: {exc}",
            })
            result["ok"] = False
            result["cases"].append(case)
            continue
        try:
            with contextlib.redirect_stdout(captured_out), contextlib.redirect_stderr(captured_err):
                got = execute_example(source, namespace)
            ok = got == expected
            case.update({
                "ok": ok,
                "expected": repr(expected),
                "got": repr(got),
                "stdout": captured_out.getvalue(),
                "stderr": captured_err.getvalue(),
            })
        except Exception:
            case.update({
                "ok": False,
                "expected": repr(expected),
                "got": None,
                "error": traceback.format_exc(),
                "stdout": captured_out.getvalue(),
                "stderr": captured_err.getvalue(),
            })
            ok = False
        if not ok:
            result["ok"] = False
        result["cases"].append(case)

    print(json.dumps(result, ensure_ascii=False))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
