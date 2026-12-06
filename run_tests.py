"""Run the automated tests and enforce the project's coverage target."""
import subprocess
import sys
from pathlib import Path


def main():
    root = Path(__file__).resolve().parent
    commands = [
        ["-m", "coverage", "erase"],
        ["-m", "coverage", "run", "--source=main", "-m", "unittest", "discover", "-s", "tests", "-t", ".", "-v"],
        ["-m", "coverage", "report", "-m", "--fail-under=80"],
        ["-m", "coverage", "html"],
    ]
    for command in commands:
        result = subprocess.run([sys.executable, *command], cwd=root)
        if result.returncode:
            return result.returncode
    return 0


if __name__ == "__main__":
    sys.exit(main())
