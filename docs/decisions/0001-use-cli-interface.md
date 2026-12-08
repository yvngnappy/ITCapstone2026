# 1. Use CLI Interface Instead of GUI or Web
 
**Status:** Approved  
**Date:** 2026-11-11
 
## Context
 
We needed a user interface for the Phishing Email Checker. The options considered were: 
- A graphical user interface (GUI) using a toolkit like Tkinter.
- A web-based interface a Flask or Django.
- A command-line interface (CLI) with a numbered menu.
 
A graphical or web-based application could provide a more visual and interactive experience. Our team wanted to keep the project simple, lightweight, and easy to run.
 
## Decision

 We will use a command-line interface (CLI) with a numbered menu for the Phishing Email Checker.

The application runs in a terminal and allows users to select from six options:

1. Enter an email message.
2. Load an .eml or .txt file.
3. Display email content.
4. Save a report.
5. Clear the current message.
6. Exit the application.
 
## Consequences
  
- Easier: 
  - Faster and simpler to develop using standard Python functions.
  - No additional GUI libraries, web frameworks, or external dependencies are required. 
  - Runs in any terminal on Windows, macOS, or Linux.
- Harder:
  - The interface is less visual than a graphical or web-based application. 
  - Users must interact with the application through terminal commands and text. 
  - Email content is displayed as plain text rather than rich formatting.
