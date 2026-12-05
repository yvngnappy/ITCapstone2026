# ITCapstone2026

This program runs a user-friendly phishing detection system for college faculty and students to use to verify suspicious emails and messages from unknown senders. 

## Status

**Complete**

## Team

- Name: Nytavia Tyson
- Name: Darien Caruthers
- Name: Emmanuel James

## Repository Information
- **Repository**: https://github.com/yvngnappy/ITCapstone2026
- **Branch**: Final-submission
- **Project**: Phishing Email Checker
- **Institution**: Columbus State University

## Languages, Runtimes, and Versions

| Component | Requirement |
|---|---|
| Programming Language | Python 3 |
| Recommended Python Version | Python 3.11 |
| User Interface | Command-Line Interface (CLI) |
| Version Control | Git |
| Repository Hosting | Github |
| Testing Framework | Python unittest |
| Code Coverage | Coverage.py 7.x |
| Operation System | Windows, macOS, or Linux |

The application uses the Python Standard Library. No external runtime packages are required.

## Core Features

- Manual email message entry.
- Loading '.eml' and '.txt' email files.
- Extraction of sender information.
- Extraction of email subject lines. 
- Identification of embedded URLs.
- Display of email content.
- Generation of email analysis reports.
- Saving reports as text files.
- Clearing previously entered messages.
- Handling common file-access errors.

## Final Repository Structure

The intended final repository structure is:

```text
ITCapstone2026/
│
├── main.py
├── README.md
├── README2.md
├── requirements.txt
├── .gitignore
│
├── tests/
│   └── test_main.py
│
└── docs/
    ├── setup.md
    ├── architecture.md
    ├── fresh-clone-test.md
    │
    └── decisions/
        └── 0001-use-cli-interface.md
```

### File Descriptions

| File | Description |
|---|---|
| `main.py` | Main application source code |
| `README.md` | Project documentation and execution instructions |
| `README2.md` | Project directory structure |
| `requirements.txt` | Testing and development dependencies |
| `.gitignore` | Excludes unnecessary and sensitive files |
| `tests/test_main.py` | Automated unit tests |
| `docs/setup.md` | Installation and setup instructions |
| `docs/architecture.md` | Application architecture |
| `docs/fresh-clone-test.md` | Fresh clone testing documentation |
| `docs/decisions/` | Architectural decision records |

## Installation Instructions

### Step 1: Install Python (If Not Already Installed)

The Phishing Email Checker requires Python 3. Python 3.11 is the recommended version for this program.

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
or
python -m pip --version
```

If `python` is not recognized but `py` works, use:

```powershell
py --version
or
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
or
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
or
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


### Step 2: Clone the Repository

Open a terminal or command prompt and execute:

```bash
git clone --branch Final-submission https://github.com/yvngnappy/ITCapstone2026.git
```

### Step 3: Navigate to the Repository

```bash
cd ITCapstone2026
```

### Step 4: Verify Python Installation

```bash
python --version
```

Python 3.11 is recommended.

If your operating system uses `python3` instead of `python`, use:

```bash
python3 --version
```

### Step 5: Create a Virtual Environment
**Windows (PowerShell or Command Prompt):**

```powershell
python -m venv .venv
```
If the `python` command is not recognized, try:
```powershell
py -3 -m venv .venv
```
**Linux/macOS):**
```bash
python -m venv .venv
```

If virtual environment fails on Ubuntu, Debian, or Kali Linux, ensure to install the required package:

```bash
sudo apt update
sudo apt install python3-venv python3-pip
```
Then repeat the virtual environment creation command.
### Step 6: Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell prevents script execution, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```
Then retry:

```powershell
.\.venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```cmd
.venv\Scripts\activate.bat
```

**Linux or macOS:**

```bash
source .venv/bin/activate
```
Verify the active Python environment:

```bash
python -c "import sys; print(sys.executable)"
```
### Step 7: Install Dependencies

Linux/macOS:

```bash
python3 -m pip install -r requirements.txt
```
Verify that Coverage.py was succussfully installed:

```bash
python -m coverage --version
```
If activating the virtual environment is unsuccessful, install the dependencies using the virtual environment's Python executable directly.

Windows PowerShell:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt 
```

Windows Command Prompt:
```cmd
.venv\Scripts\python.exe -m pip install -r requirements.txt 
```

Linux/macOS:

```bash
.venv/bin/python3 -m pip install -requirements.txt
```

The application uses the Python Standard Library.
Coverage.py is required for generating code coverage reports.

The requirements.txt file must be present in the final repository
before executing this command.

## Configuration and Environment Variables

The Phishing Email Checker does not require configuration files,
environment variables, or external services.

| Configuration Item | Value |
|---|---|
| Configuration File | Not Applicable |
| Environment File | Not Applicable |
| Environment Variables | None |
| API Keys | None |
| External Services | None |
| Authentication Credentials | None |

No additional configuration is necessary.

## Database Setup and Seed Data

The application does not use a database.

| Database Requirement | Status |
|---|---|
| Database Installation | Not Required |
| Database Configuration | Not Required |
| Database Migrations | Not Required |
| Seed Data | Not Required |

Email information is processed during application execution.
Reports are saved locally when requested by the user.

## Starting the Application

From the repository's root directory, execute:

```bash
python main.py
```

Alternatively, on systems that use Python 3 explicitly:

```bash
python3 main.py
```

## Application URL and Port

The Phishing Email Checker is a standalone command-line application.

| Item | Value |
|---|---|
| Application URL | Not Applicable |
| Hosted URL | Not Applicable |
| Network Port | Not Applicable |
| Web Server | Not Required |

The application runs locally within the user's terminal.

## Test Accounts and User Roles

The application does not require authentication or implement
role-based access control.

| Item | Value |
|---|---|
| User Roles | None |
| Test Usernames | Not Applicable |
| Test Passwords | Not Applicable |
| Login Required | No |

All application functionality is accessible directly through
the command-line interface.

## Application Usage

After starting the application, the following menu is displayed:

```text
Phishing Email Checker

1. Enter an email message
2. Load an .eml or .txt file
3. Display email content
4. Save report
5. Clear current message
6. Exit

Choose an option:
```

### Option 1: Enter an Email Message

Allows users to manually paste an email message into the program.

Enter `END` on a separate line when finished.

### Option 2: Load an Email File

Allows users to load an existing `.eml` or `.txt` file.

Enter the filename or full file path when prompted.

### Option 3: Display Email Content

Displays the following information:

- Email sender.
- Email subject.
- Number of detected URLs.
- Extracted URLs.
- Email message content.

### Option 4: Save Report

Generates and saves an email analysis report.

Example filename:

```text
report.txt
```

The report contains the extracted email information and a timestamp.

### Option 5: Clear Current Message

Removes the currently loaded email information from the application's
active variables so another email can be examined.

### Option 6: Exit

Terminates the application.

## Example Email

The following fictional email can be used to demonstrate
the application's functionality:

```text
From: notification@example.com
Subject: Urgent Account Verification

Your account requires immediate verification.

Please visit the following website:

http://example.com/account-verification

Failure to verify your account may result in account suspension.
```

The application should extract the sender, subject, message content,
and embedded URL.

Users can manually examine potential phishing indicators such as
urgent language, authentication requests, suspicious URLs,
and threats of account suspension.

## System Architecture

The application follows a modular architecture that separates
user interaction, email parsing, URL extraction, and report generation.

```text
             User Input
                  |
                  v
       Command-Line Interface
                  |
                  v
      Email Input / File Reader
                  |
                  v
            Email Parser
                  |
                  v
           URL Extraction
                  |
                  v
           Report Generator
                  |
          +-------+-------+
          |               |
          v               v
    Console Output    Saved Report
```

### Core Functions

| Function | Description |
|---|---|
| `read_email_file()` | Reads and parses supported email files |
| `analyze_email()` | Extracts URLs using regular expressions |
| `print_report()` | Displays email information and URLs |
| `save_report()` | Saves an email analysis report |
| `main()` | Controls the application menu and execution |

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Primary programming language |
| `re` | Regular expressions and URL extraction |
| `datetime` | Report timestamps |
| `email` | Email parsing |
| `BytesParser` | Processing EML files |
| `unittest` | Automated unit testing |
| Coverage.py | Measuring code coverage |
| Git | Version control |
| GitHub | Repository hosting and collaboration |

## Automated Testing

Automated tests are located in:

```text
tests/test_main.py
```

After the test file has been implemented, run all automated tests
from the repository's root directory:

```bash
python -m unittest discover -s tests -v
```

## Code Coverage

### Step 1: Install Coverage.py

```bash
python -m pip install -r requirements.txt
```

### Step 2: Execute Tests with Coverage

```bash
python -m coverage run --source=main -m unittest discover -s tests -v
```

### Step 3: Display the Coverage Report

```bash
python -m coverage report -m --fail-under=80
```

The `--fail-under=80` option causes the command to return a failure
status if the application does not achieve 80% code coverage.

### Step 4: Generate an HTML Coverage Report

```bash
python -m coverage html
```

Open the following file in a web browser:

```text
htmlcov/index.html
```

## Functional Testing

| Test ID | Test Case | Expected Result |
|---|---|---|
| TC-01 | Start application | Main menu displays |
| TC-02 | Enter email manually | Email is accepted |
| TC-03 | Load TXT file | Email content is retrieved |
| TC-04 | Load EML file | Email fields are extracted |
| TC-05 | Analyze email with URLs | Supported URLs are extracted |
| TC-06 | Analyze email without URLs | No URLs are reported |
| TC-07 | Enter nonexistent filename | File-access error is handled |
| TC-08 | Load unsupported file type | Error message is displayed |
| TC-09 | Save report | Report file is created |
| TC-10 | Clear current message | Active email information is cleared |
| TC-11 | Enter invalid menu selection | User is prompted again |
| TC-12 | Select exit | Application terminates |

## Security and Privacy

The Phishing Email Checker is designed to examine suspicious email
messages without automatically opening URLs or executing attachments.

The following security practices are maintained as requirements:

- Email information is processed locally.
- Suspicious URLs are not automatically opened.
- Email attachments are not intentionally executed.
- Passwords must not be committed to the repository.
- API keys must not be committed to the repository.
- Private keys must not be committed to the repository.
- Confidential emails and reports must not be committed.
- Generated files and virtual environments should be excluded
  through the `.gitignore` file.

Users should store exported reports securely because they may
contain sensitive information.

## Known Limitations

The current application assists users with manual phishing
investigation through email parsing and URL extraction.

The application does not currently provide:

- Automated phishing classification.
- Phishing risk scoring.
- Website reputation verification.
- Malware scanning.
- Attachment analysis.
- SPF, DKIM, or DMARC authentication verification.
- Comprehensive HTML email analysis.
- Real-time email monitoring.

The application should not be considered a replacement for
professional cybersecurity solutions.

## Future Improvements

Potential future improvements include:

- Automated rule-based phishing detection.
- Phishing risk scoring.
- Suspicious authentication request detection.
- Urgent or threatening language detection.
- Suspicious financial request detection.
- Sender impersonation detection.
- URL reputation analysis.
- Machine-learning-based email classification.
- Graphical user interface.
- Enhanced report generation.

## Supporting Documentation

Additional documentation is available below:

- [Setup Guide](docs/setup.md)
- [System Architecture](docs/architecture.md)
- [Fresh Clone Test](docs/fresh-clone-test.md)
- [CLI Architectural Decision Record](docs/decisions/0001-use-cli-interface.md)

## Team Contributions

Contribution history can be reviewed using:

```bash
git shortlog -sn HEAD
```

Commit history can be reviewed using:

```bash
git log --oneline
```

## References

- [Python Documentation](https://docs.python.org/3/)
- [Python Email Package](https://docs.python.org/3/library/email.html)
- [Python Regular Expressions](https://docs.python.org/3/library/re.html)
- [Python Unit Testing](https://docs.python.org/3/library/unittest.html)
- [Coverage.py Documentation](https://coverage.readthedocs.io/)
- [GitHub Documentation](https://docs.github.com/)
- [CISA: Recognize and Report Phishing](https://www.cisa.gov/secure-our-world/recognize-and-report-phishing)

## Disclaimer

The Phishing Email Checker was developed for educational purposes
and cybersecurity awareness as part of the Columbus State University
IT Senior Capstone Project.

The application assists users in examining suspicious email messages
but does not guarantee that a message is safe or malicious.

---

**Phishing Email Checker | ITCapstone2026**

Columbus State University

Developed by Nytavia Tyson, Darien Caruthers, and Emmanuel James.

```bash
git clone https://github.com/yvngnappy/ITCapstone2026.git
cd ITCapstone2026
python3 -m venv .venv
python main.py
```
