# Automated testing and coverage

Copy the files in this package into the existing repository root, preserving the tests directory. Replace the previous main.py and tests/test_main.py. No external runtime packages are necessary. Coverage.py is a testing dependency.

From the repository root in Git Bash on Windows:

```bash
python -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements.txt
python run_tests.py
```

Alternatively, run the commands individually:

```bash
python -m unittest discover -s tests -t . -v
python -m coverage erase
python -m coverage run --source=main -m unittest discover -s tests -t . -v
python -m coverage report -m --fail-under=80
python -m coverage html
```

Open htmlcov/index.html in a browser. The runner exits with a nonzero status if a command fails or the coverage target is not met. It measures only main.py, not the tests.

Verification: Python 3.13.5, Coverage.py 7.13.3: 23 tests passed, 204 statements, 5 missed, 98% rounded statement coverage. Results may vary with Python version. The current GitHub main.py was preserved except for removing the unused `import pkg` line. No GitHub files were modified.
