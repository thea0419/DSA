"""
Test runner for the DSA Interview Prep project.

Walks every topic folder, runs each problem file (easy_*.py, medium_*.py,
hard_*.py) as a subprocess, and reports a pass/fail summary. Each problem
file is expected to run its own assert-based tests in its
`if __name__ == "__main__":` block and exit non-zero on failure.

Usage:
    python3 run_all_tests.py
"""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent
PROBLEM_PREFIXES = ("easy_", "medium_", "hard_")


def find_problem_files():
    files = []
    for topic_dir in sorted(ROOT.iterdir()):
        if not topic_dir.is_dir() or topic_dir.name.startswith("."):
            continue
        for f in sorted(topic_dir.glob("*.py")):
            if f.name.startswith(PROBLEM_PREFIXES):
                files.append(f)
    return files


def main():
    files = find_problem_files()
    if not files:
        print("No problem files found yet.")
        return 1

    results = []
    for f in files:
        rel = f.relative_to(ROOT)
        proc = subprocess.run(
            [sys.executable, str(f)],
            capture_output=True,
            text=True,
            cwd=str(ROOT),
        )
        ok = proc.returncode == 0
        results.append((rel, ok, proc.stdout, proc.stderr))
        status = "PASS" if ok else "FAIL"
        print(f"[{status}] {rel}")
        if not ok:
            print(f"    stdout: {proc.stdout.strip()}")
            print(f"    stderr: {proc.stderr.strip()}")

    passed = sum(1 for _, ok, _, _ in results if ok)
    total = len(results)
    print(f"\n{passed}/{total} problem files passed.")
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(main())
