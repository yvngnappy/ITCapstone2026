"""
Phishing Classifier Python Code
"""


import re
from datetime import datetime
from email import policy
from email.parser import BytesParser
from pathlib import Path

NOT_PROVIDED = "Not provided"

def extract_headers(message):
    """Extract sender and subject from a plain-text email."""
    sender = NOT_PROVIDED
    subject = NOT_PROVIDED
    for line in message.splitlines():
        if not line.strip():
            break
        if line.lower()/startwith("from:"):
            sender  = line[5:].strip() or NOT_PROVIDED
        elif line.lower().startwith("subject:"):
            subject = line[8:].strip() or NOT_PROVIDED
            
    return sender, subject

def read_email_file(file_name):

    path = Path(file_name)
    extension = path.suffix.lower()

    
    try:
        if extension == ".txt":
            message = path.read_text(
                encoding = "uft-8-sig",
                errors = "replace"
            )
            sender, sbuject = extract_headers(message)
            return message, sender, subject
            
        with path.open("rb") as file:
            email_message = BytesParser(
                policy=policy.default
            ).parse(file)

        sender = str(
            email_message.get("From") or NOT_PROVIDED
        )
        subject = str(
            email_message.get("Subject") or NOT_PROVIDED
        )

        body_parts = []
        body = email_message.get_body(
            preferencelist=("plain", "html")
        )

        if body is not None:

            try:
                content = body.get_content()
                
                if isinstance(content, str):
                    body_parts.append(content)
            except (Unicode, LookupError):
                payload = body.get_payload(decode=True)
                if payload is not None:
                    body_parts.append(
                        payload.decode(
                            "utf-8",
                            errors="replace"
                        )
                    )
        return  "\n".join(body_parts), sender, subject
    except OSError:
        print("Could not open that file.")
        return None, None, None

def analyze_email(message):
    links = re.findall(
        r"https?://[^\s<>\"']+|www\.[^\s<>\"']+",
        message,
        re.IGNORECASE
    )

    return links


def print_report(message, sender="Not provided",
                 subject="Not provided"):
    links = analyze_email(message)

    print("\n" + "=" * 50)
    print("PHISHING EMAIL CHECKER REPORT")
    print("=" * 50)

    print(f"Sender: {sender}")
    print(f"Subject: {subject}")
    print(f"Links found: {len(links)}")

    print("\nLinks:")
    if links:
        for link in links:
            print("- " + link)
    else:
        print("- No links found.")

    print("\nFull Email Content:")
    print("-" * 50)
    print(message)
    print("-" * 50)

    print("\nNote:")
    print("This program displays email content and links.")
    print("It does not determine whether an email is phishing.")
    print("Review the message and links carefully.")


def save_report(message, sender="Not provided",
                subject="Not provided"):
    report_file = input(
        "Enter a report name (example: report.txt): "
    ).strip()

    if not report_file:
        print("No file name entered.")
        return

    links = analyze_email(message)

    try:
        with open(
            report_file, "w", encoding="utf-8"
        ) as file:
            file.write("Phishing Email Checker Report\n")
            file.write(
                "Created: "
                + datetime.now().strftime("%Y-%m-%d %H:%M")
                + "\n\n"
            )

            file.write(f"Sender: {sender}\n")
            file.write(f"Subject: {subject}\n")
            file.write(f"Links found: {len(links)}\n\n")

            file.write("Links:\n")
            if links:
                for link in links:
                    file.write("- " + link + "\n")
            else:
                file.write("- No links found.\n")

            file.write("\nFull Email Content:\n")
            file.write("=" * 50 + "\n")
            file.write(message)
            file.write("\n" + "=" * 50 + "\n")

        print("Report saved.")

    except OSError:
        print("Could not save the report.")


def main():
    current_message = ""
    current_sender = "Not provided"
    current_subject = "Not provided"

    while True:
        print("\nPhishing Email Checker")
        print("1. Enter an email message")
        print("2. Load an .eml or .txt file")
        print("3. Display email content")
        print("4. Save report")
        print("5. Clear current message")
        print("6. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            print(
                "Paste the email below. "
                "Enter END on a separate line when finished."
            )

            lines = []

            while True:
                line = input()
                if line.strip().upper() == "END":
                    break
                lines.append(line)

            current_message = "\n".join(lines)
            current_sender = "Not provided"
            current_subject = "Not provided"

            for line in current_message.splitlines():
                if line.lower().startswith("from:"):
                    current_sender = line[5:].strip()
                elif line.lower().startswith("subject:"):
                    current_subject = line[8:].strip()

            print("Message added.")

        elif choice == "2":
            file_name = input(
                "Enter the path to an .eml or .txt file: "
            ).strip()

            message, sender, subject = read_email_file(file_name)

            if message is not None:
                current_message = message
                current_sender = sender
                current_subject = subject
                print("File loaded successfully.")

        elif choice == "3":
            if current_message.strip():
                print_report(
                    current_message,
                    current_sender,
                    current_subject
                )
            else:
                print("Enter or load an email first.")

        elif choice == "4":
            if current_message.strip():
                save_report(
                    current_message,
                    current_sender,
                    current_subject
                )
            else:
                print("Enter or load an email first.")

        elif choice == "5":
            current_message = ""
            current_sender = "Not provided"
            current_subject = "Not provided"
            print("Current message cleared.")

        elif choice == "6":
            print("Exiting Phishing Email Checker.")
            break

        else:
            print("Please choose a number from 1 to 6.")


if __name__ == "__main__":
    main()

