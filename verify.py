"""Check the answer key against real test runs.

For every problem:
- a problem with a bug (it has fixed.py) must FAIL its tests with solution.py and PASS with fixed.py;
- a problem with no bug (no fixed.py) must PASS its tests with solution.py.

Usage: python verify.py
"""

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "problems"


def tests_pass(problem: Path, implementation: Path) -> bool:
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(implementation, Path(tmp, "impl.py"))
        shutil.copy(problem / "test_solution.py", Path(tmp, "test_solution.py"))
        result = subprocess.run(
            [sys.executable, "-m", "unittest", "-q", "test_solution"],
            cwd=tmp, capture_output=True, text=True,
        )
        return result.returncode == 0


def main() -> int:
    ok = True
    for problem in sorted(p for p in ROOT.iterdir() if p.is_dir()):
        buggy = (problem / "fixed.py").exists()
        solution_passes = tests_pass(problem, problem / "solution.py")
        if buggy:
            fixed_passes = tests_pass(problem, problem / "fixed.py")
            good = (not solution_passes) and fixed_passes
            detail = f"solution {'passes' if solution_passes else 'fails'}, fixed {'passes' if fixed_passes else 'fails'}"
        else:
            good = solution_passes
            detail = f"no bug: solution {'passes' if solution_passes else 'fails'}"
        ok = ok and good
        print(f"{'OK  ' if good else 'BAD '} {problem.name:22} {detail}")
    print("All problems match the answer key." if ok else "Answer key and tests disagree.")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
