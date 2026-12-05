else:
        lines.extend([
            "- Few or no phishing indicators were detected.",
            "- Continue to exercise normal security precautions.",
        ])
    lines.extend([
        "", "Disclaimer: This tool uses rule-based detection.",
        "It cannot guarantee whether an email is safe or malicious.",
        "The score is a heuristic, not a probability.", separator,
    ])
    return "\n".join(lines)


def print_report(message, sender=NOT_PROVIDED, subject=NOT_PROVIDED):
    print("\n" + build_report(message, sender, subject))


def save_report(message, sender=NOT_PROVIDED, subject=NOT_PROVIDED):
    report_file = input("Enter a report name (example: report.txt): ").strip()
    if not report_file:
        print("No file name entered.")
        return
    path = Path(report_file)
    if not path.suffix:
        path = path.with_suffix(".txt")
    elif path.suffix.lower() != ".txt":
        print("Please use a .txt extension for the report.")
        return
    try:
        report = build_report(message, sender, subject)
        with path.open("x", encoding="utf-8") as file:
            file.write("Phishing Email Checker Report\n")
            file.write(report + "\n")
        print("Report saved.")
    except FileExistsError:
        print("A report with that name already exists. Choose another name.")
    except (OSError, ValueError):
        print("Could not save the report.")


def main():
    current_message = ""
    current_sender = NOT_PROVIDED
    current_subject = NOT_PROVIDED
    has_message = False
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
            print("Paste the email below. Enter END on a separate line when finished.")
            lines = []
            while True:
                line = input()
                if line.strip().upper() == "END":
                    break
                lines.append(line)
            message = "\n".join(lines)
            if not message.strip():
                print("No email content entered.")
                continue
            current_message = message
            current_sender, current_subject = extract_headers(message)
            has_message = True
            print("Message added.")
        elif choice == "2":
            file_name = input("Enter the path to an .eml or .txt file: ").strip().strip('"')
            message, sender, subject = read_email_file(file_name)
            if message is not None:
                current_message = message
                current_sender = sender
                current_subject = subject
                has_message = True
                print("File loaded successfully.")
        elif choice == "3":
            if has_message:
                print_report(current_message, current_sender, current_subject)
            else:
                print("Enter or load an email first.")
        elif choice == "4":
            if has_message:
                save_report(current_message, current_sender, current_subject)
            else:
                print("Enter or load an email first.")
        elif choice == "5":
            current_message = ""
            current_sender = NOT_PROVIDED
            current_subject = NOT_PROVIDED
            has_message = False
            print("Current message cleared.")
        elif choice == "6":
            print("Exiting Phishing Email Checker.")
            break
        else:
            print("Please choose a number from 1 to 6.")


if __name__ == "__main__":
    main()
