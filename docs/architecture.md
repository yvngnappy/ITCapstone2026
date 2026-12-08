  # Architecture
 
## Overview
The Phishing Email Checker is a command-line application written in Python. It uses Python's built-in libraries to read email files, identify links, display email information, and save reports. The application provides a menu-driven interface that allows users to manually enter an email or load an existing .eml or .txt file. The program runs locally and does not connect to external services.
 
## Components
 
| Part             | Job                                                  | Technology                 |
|------------------|------------------------------------------------------|----------------------------|
| CLI Menu         | Presents options and reads user input (1-6)          | Python `input()`/`print()` |
| Email Reader     | Opens and parses `.eml` or `.txt` email files and extracts available sender, subject, and message information.       | Python `email` module      |
| Text Analyzer    | Extracts plain-text parts and searches for URLs      | Python `re` (regex)        |
| Report Generator | Displays email information and links on the screen or saves the results to a text file. | Python file handling and datetime|
 
## Data Flow
 
1. **User selects “Load an .eml or .txt file” (Option 2):** The program asks for a file path.
2. **Email file selection: The application asks the user to enter the path to an email file.
3. **Email parsing: The read_email_file() function reads the selected file. For .eml files, the Python email parser extracts available sender and subject information and reads the plain-text email body. For .txt files, the program reads the text and looks for lines beginning with From: and Subject:.
4. **Storing email information: The extracted sender, subject, and message content are stored in the variables current_sender, current_subject, and current_message.
5. **Displaying the report: The user selects option 3, labeled "Display email content." The application calls print_report() to display the email information.
6. **Identifying links: The print_report() function calls analyze_email() to search the email content for URLs using a regular expression.
7. **Printing the results: The application displays the sender, subject, number of links found, identified links, and full email content in the terminal.
8. **Saving the report: If the user selects option 4, the save_report() function asks for a filename and saves the email information, identified links, and creation timestamp in a text file.
 
## Security Notes
 
- Email Content: The application reads email messages as text. It does not execute embedded scripts or automatically open links or attachments. Users should still avoid opening suspicious attachments outside the application.
Malicious Links: The application identifies and displays URLs found in email messages but does not determine whether those links are malicious or safe. Users should never click suspicious links simply because they appear in the report.
- File Handling: The application supports .eml and .txt files. For multipart .eml files, it reads plain-text content and skips attachments. Users should be cautious when handling unfamiliar email files.
- Sensitive Information: Saved reports contain the full email content, sender information, subject, and identified links. Emails may contain private or confidential information, so users should protect saved reports and delete them when they are no longer needed.
- Input Validation: The application checks for supported file extensions and handles certain file-reading errors. However, it does not perform comprehensive validation of email content. Users should review the report carefully because malformed or unusual email files may produce incomplete information.
- Local Processing: The application processes email content locally and does not include an implemented encryption or secure transmission feature. Users should avoid entering real passwords, financial information, or other sensitive personal information.
```
