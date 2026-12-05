"""
Phishing Classifier Python Code
"""


import re
from datetime import datetime
from email import policy
from email.parser import BytesParser
from pathlib import Path
from urllib.parse import urlsplit
from ipaddress import ip_address

NOT_PROVIDED = "Not provided"

def extract_headers(message):
    """Extract sender and subject from a plain-text email."""
    sender = NOT_PROVIDED
    subject = NOT_PROVIDED
    for line in message.splitlines():
        if not line.strip():
            break
        if line.lower().startswith("from:"):
            sender = line[5:].strip() or NOT_PROVIDED
        elif line.lower().startswith("subject:"):
            subject = line[8:].strip() or NOT_PROVIDED
            
    return sender, subject

def read_email_file(file_name):
    # Read a .txt or .eml file and return email information.
    
    path = Path(file_name)
    extension = path.suffix.lower()

    if extension not in (".eml", ".txt"):
        print("Please select an .eml or .txt file.")
        return None, None, None
    
    try:
        # Read plain-text email files
        if extension == ".txt":
            message = path.read_text(
                encoding = "utf-8-sig",
                errors = "replace"
            )
            sender, subject = extract_headers(message)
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
            except (UnicodeError, LookupError):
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
        r"\b(?:https?://|www\.)[^\s<>\"']+",
        message,
        flags = re.IGNORECASE
    )

    return [
        link.rstrip(".,;!?")
        for link in links
    ]

def detect_phishing_indicators(
    message,
    sender=NOT_PROVIDED,
    subject=NOT_PROVIDED
):
    """Detect phishing indicators and calculate risk."""
    text = f"{subject}\n{message}".lower()
    indicators = {}
    rules = [
        (
            "Urgent or threatening language",
            2,
            [
                "immediately",
                "urgent action",
                "act now",
                "account suspended",
                "account will be closed",
                "final warning"
            ]
        ),
        (
            "Request for authentication or credentials",
            3,
            [
                "verify your account",
                "confirm your password",
                "enter your password",
                "login credentials",
                "security code",
                "one-time password"
            ]
        ),
        (
            "Request for money or financial information",
            3,
            [
                "wire transfer",
                "send money",
                "credit card number",
                "bank account number",
                "gift card payment",
                "pay immediately"
            ]
        ),
        (
            "Unexpected prize or reward",
            2,
            [
                "claim your prize",
                "you have won",
                "lottery winner",
                "claim your reward",
                "free gift card"
            ]
        ),
        (
            "Adult-content or dating lure",
            1,
            [
                "adult content",
                "explicit photos",
                "secret admirer",
                "private dating profile",
                "waiting for you",
                "curious? ;)",
                "the fun ones are in here",
                "only the naughty ones",
                "from a night we should repeat",
                "I noticed your picture."
                
            ]
        )
    ]
    for label, points, phrases in rules:
        if any(
            re.search(
                r"\b" + re.escape(phrase) + r"\b",
                text
            )
            for phrase in phrases
        ):
            indicators[label] = points
    if (
        not sender.strip()
        or sender.strip().lower() == NOT_PROVIDED.lower()
    ):
        indicators["Missing sender information"] = 1
    shorteners = {
        "bit.ly",
        "tinyurl.com",
        "t.co",
        "ow.ly",
        "is.gd",
        "buff.ly"
    }
    for link in analyze_email(message):
        try:
            url = urlsplit(
                link if "://" in link
                else "https://" + link
            )
            host = (url.hostname or "").lower().rstrip(".")
        except ValueError:
            indicators["Potentially deceptive URL structure"] = 2
            continue
        if url.scheme.lower() == "http":
            indicators["Unencrypted HTTP link"] = 1
        try:
            ip_address(host)
        except ValueError:
            pass
        else:
            indicators["IP address used as URL hostname"] = 3
        if host in shorteners:
            indicators["Shortened URL"] = 2
        if (
            not host
            or url.username is not None
            or any(
                part.startswith("xn--")
                for part in host.split(".")
            )
        ):
            indicators["Potentially decpetive URL structure"] = 2
        score = sum(indicators.values())
        if score >= 6:
            risk = "High"
        elif score >= 3:
            risk = "Moderate"
        else:
            risk = "Low"
        return score, risk, indicators
        
def safe_text(value):
    """Escape terminal control characters in email content."""
    return "".join(
        char
        if char.isprintable() or char in "\n\t"
        else f"\\u{ord(char):04x}"
        for char in str(value)
    )

def build_report(
    message,
    sender=NOT_PROVIDED,
    subject=NOT_PROVIDED
):
    """Generate an email analysis and phishing risk report."""
    
    links = analyze_email(message)

    score, risk, indicators = detect_phishing_indicators(
        message,
        sender,
        subject
    )
    separator = "=" * 50
    lines = [
        separator,
        "PHISHING EMAIL CHECK REPORT",
        separator,
        f"Created: {datetime.now():%Y-%m-%d %H:%M}",
        f"Sender: {safe_text(sender)}",
        f"Subject: {safe_text(subject)}",
        f"Links found: {len(links)}",
        "",
        "PHISHING RISK ASSESSMENT",
        "-" * 50,
        f"Risk Score: {score}/20",
        f"Risk Level: {risk}",
        f"Indicators Detected: {len(indicators)}",
        "",
        "Phishing Indicators:"
    ]
    if indicators:
        for indicator, points in indicators.items():
            lines.append(
                f" - {indicator} (+{points} points)"
            )
    else:
        lines.append("- No phishing indicators detected.")
    lines.extend([
        "",
        "LINK ANALYSIS",
        "-" * 50,
        f"Links found: {len(links)}",
        "",
        "Links:"
    ])
    if links:
        lines.extend(
            f"- {safe_text(link)}"
            for link in links
        )
    else:
        lines.append("- No links found.")
        
    lines.extend([
        "",
        "Full Email Content:",
        "-" * 50,
        safe_text(message),
        "-" * 50,
        "",
        "RECOMMENDATIONS",
        "-" * 50
    ])
    if risk == "High":
        lines.extend([
            "- Do not open any suspicious links.",
            "- Do not provide personal information.",
            "- Report the email to your IT security department.",
            "- Verify the sender through a trusted source."
        ])
    elif risk == "Moderate":
        lines.extend([
            "- Exercise caution.",
            "- Verify the sender's identity.",
            "- Investigate suspicious links before interacting."
        ])
    else:
        lines.extend([
            "- Few or no phishing indicators were detected.",
            "- Continue to exercise normal security precautions."
        ])
    lines.extend([
        "",
        "Disclaimer: This tool uses rule-based detection.",
        "It cannot guarantee whether an email is safe or malicious.",
        separator
    ])
    return "\n".join(lines)

def print_report(
    message,
    sender=NOT_PROVIDED,
    subject=NOT_PROVIDED):

    print(
        "\n" + build_report(
            message,
            sender,
            subject
        )
    )

def save_report(message,
                sender="Not provided",
                subject="Not provided"):
    report_file = input(
        "Enter a report name (example: report.txt): "
    ).strip()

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
        with path.open("x", encoding="utf-8") as file:
            file.write("Phishing Email Checker Report\n")
            file.write(
                build_report(
                    message,
                    sender,
                    subject
                ) + "\n"
            )
        print("Report saved.")
        
    except FileExistsError:
        print(
            "A report with that name already exists. "
            "Choose another name."
        )
        
    except OSError:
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
            message = "\n".join(lines)

            if not message.strip():
                print("No email content entered.")
                continue
            current_message = message

            current_sender, current_subject = (
                extract_headers(message)
            )

            has_message = True

            print("Message added.")

        elif choice == "2":
            file_name = input(
                "Enter the path to an .eml or .txt file: "
            ).strip().strip('"')

            message, sender, subject = read_email_file(file_name)

            if message is not None:
                current_message = message
                current_sender = sender
                current_subject = subject

                has_message = True
                
                print("File loaded successfully.")

        elif choice == "3":
            if has_message:
                print_report(
                    current_message,
                    current_sender,
                    current_subject
                )
            else:
                print("Enter or load an email first.")

        elif choice == "4":
            if has_message:
                save_report(
                    current_message,
                    current_sender,
                    current_subject
                )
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
