
import re
from datetime import datetime
from email import policy
from email.parser import BytesParser
import os


def read_email_file(file_name):
    try:
        if file_name.lower().endswith(".eml"):
            with open(file_name, "rb") as file:
                email_message = BytesParser(
                    policy=policy.default
                ).parse(file)

            sender = email_message.get("From", "Not provided")
            subject = email_message.get("Subject", "Not provided")

            body_parts = []

            if email_message.is_multipart():
                for part in email_message.walk():
                    if part.get_content_type() == "text/plain":
                        if part.get_content_disposition() != "attachment":
                            try:
                                body_parts.append(part.get_content())
                            except Exception:
                                continue
            else:
                if email_message.get_content_type() == "text/plain":
                    try:
                        body_parts.append(email_message.get_content())
                    except Exception:
                        pass

            body = "\n".join(body_parts)

            if not body.strip():
                with open(file_name, "rb") as file:
                    body = file.read().decode(
                        "utf-8", errors="replace"
                    )

            return body, sender, subject

        elif file_name.lower().endswith(".txt"):
            with open(
                file_name, "r", encoding="utf-8", errors="replace"
            ) as file:
                message = file.read()

            sender = "Not provided"
            subject = "Not provided"

            for line in message.splitlines():
                if line.lower().startswith("from:"):
                    sender = line[5:].strip()
                elif line.lower().startswith("subject:"):
                    subject = line[8:].strip()

            return message, sender, subject

        else:
            print("Please select an .eml or .txt file.")
            return None, None, None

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
    print("Do not click suspicious links.")


def save_report(message, sender="Not provided",
                subject="Not provided"):
    report_file = input(
        "Enter a report name (example: report.txt): "
    ).strip()

    if not report_file:
        print("No file name entered.")
        return

    # Automatically add .txt if the user leaves it off.
    if not report_file.lower().endswith(".txt"):
        report_file += ".txt"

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

        print(f"Report saved successfully as {report_file}")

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