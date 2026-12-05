## Step 1: Install Python (If Not Already Installed)

The Phishing Email Checker requires Python 3. Python 3.11 is the recommended version for this project.

### Check if Python is installed

Open Command Prompt, PowerShell, or a terminal and enter:

```bash
python --version
```

Alternatively, on Windows:

```powershell
py --version
```

On macOS or Linux:

```bash
python3 --version
```

If a compatible Python version is displayed, verify that pip is available using the corresponding Python command (for example, `python -m pip --version`). If both are available, proceed to the next installation step.

### Windows Installation

1. Visit [Python Downloads](https://www.python.org/downloads/).
2. Download a compatible Python 3 installer.
3. Open the downloaded installer.
4. If using the traditional installer, select **Add Python to PATH**.
5. Click **Install Now** if presented, and follow the installation instructions.
6. Close and reopen your terminal.
7. Verify the installation:

```powershell
python --version
python -m pip --version
```

If `python` is not recognized but `py` works, use:

```powershell
py --version
py -m pip --version
```

### macOS Installation

1. Visit [Python Downloads](https://www.python.org/downloads/).
2. Download a compatible macOS Python installer.
3. Open the installer and follow the installation instructions.
4. Open Terminal.
5. Verify the installation:

```bash
python3 --version
python3 -m pip --version
```

### Linux Installation (Ubuntu/Debian)

Open Terminal and execute:

```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv
```

Verify the installation:

```bash
python3 --version
python3 -m pip --version
```

These commands install the Python version provided by your Linux distribution.

### Troubleshooting

If Python is installed but the `python` command is not recognized:

- Restart the terminal.
- Verify that Python has been added to your system's PATH.
- On Windows, try using `py` instead of `python`.
- On macOS or Linux, use `python3` instead of `python`.

Once Python and pip are successfully installed, proceed to the next installation step. Create and activate a virtual environment before installing the project dependencies.
