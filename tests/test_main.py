"""Automated tests for the Phishing Email Checker (main.py)."""
import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

import main as checker

SENDER = 'sender@example.com'
SUBJECT = 'Meeting'
NORMAL = 'From: sender@example.com\nSubject: Meeting\n\nMeeting on Monday.'
PHISHING = 'Verify your account immediately. Confirm your password at http://192.0.2.10/login'


class TestHeadersAndFiles(unittest.TestCase):
    def test_extract_headers(self):
        self.assertEqual(checker.extract_headers(NORMAL), (SENDER, SUBJECT))
        self.assertEqual(checker.extract_headers('from: \nsubject: \n\nBody'),
                         (checker.NOT_PROVIDED, checker.NOT_PROVIDED))
        self.assertEqual(checker.extract_headers('Body only'),
                         (checker.NOT_PROVIDED, checker.NOT_PROVIDED))

    def test_read_txt(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'sample.txt'
            path.write_text(NORMAL, encoding='utf-8')
            self.assertEqual(checker.read_email_file(str(path)), (NORMAL, SENDER, SUBJECT))

    def test_read_eml(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'sample.eml'
            path.write_text('From: sender@example.com\nSubject: Meeting\n'
                            'MIME-Version: 1.0\nContent-Type: text/plain; charset=UTF-8\n'
                            '\nMeeting on Monday.\n', encoding='utf-8')
            body, sender, subject = checker.read_email_file(str(path))
            self.assertEqual(body.strip(), 'Meeting on Monday.')
            self.assertEqual((sender, subject), (SENDER, SUBJECT))

    def test_invalid_file(self):
        with tempfile.TemporaryDirectory() as folder, redirect_stdout(io.StringIO()) as out:
            self.assertEqual(checker.read_email_file(str(Path(folder) / 'sample.exe')),
                             (None, None, None))
            self.assertEqual(checker.read_email_file(str(Path(folder) / 'missing.txt')),
                             (None, None, None))
            self.assertIn('Please select an .eml or .txt file.', out.getvalue())
            self.assertIn('Could not open that file.', out.getvalue())


class TestDetection(unittest.TestCase):
    def test_url_extraction(self):
        self.assertEqual(checker.analyze_email('Visit https://example.com, www.example.org!'),
                         ['https://example.com', 'www.example.org'])
        self.assertEqual(checker.analyze_email('No links.'), [])

    def test_low_risk(self):
        self.assertEqual(checker.detect_phishing_indicators('Meeting on Monday.', SENDER, SUBJECT),
                         (0, 'Low', {}))

    def test_moderate_risk(self):
        score, risk, indicators = checker.detect_phishing_indicators('Verify your account.', SENDER)
        self.assertEqual((score, risk), (3, 'Moderate'))
        self.assertEqual(indicators, {'Request for authentication or credentials': 3})

    def test_high_risk(self):
        score, risk, indicators = checker.detect_phishing_indicators(PHISHING, SENDER)
        self.assertEqual((score, risk), (9, 'High'))
        self.assertEqual(len(indicators), 4)
        self.assertEqual(indicators['IP address used as URL hostname'], 3)
        self.assertEqual(indicators['Unencrypted HTTP link'], 1)

    def test_missing_sender(self):
        self.assertEqual(checker.detect_phishing_indicators('Hello'),
                         (1, 'Low', {'Missing sender information': 1}))

    def test_repeated_category(self):
        score, risk, indicators = checker.detect_phishing_indicators(
            'VERIFY YOUR ACCOUNT. Confirm your password. Verify your account.', SENDER)
        self.assertEqual((score, risk, len(indicators)), (3, 'Moderate', 1))

    def test_financial_prize_and_dating_rules(self):
        score, risk, indicators = checker.detect_phishing_indicators(
            'Send money to claim your prize. Secret admirer.', SENDER)
        self.assertEqual((score, risk, len(indicators)), (6, 'High', 3))

    def test_shortened_url(self):
        self.assertEqual(checker.detect_phishing_indicators('https://bit.ly/sample', SENDER),
                         (2, 'Low', {'Shortened URL': 2}))

    def test_deceptive_url(self):
        for url in ('https://example.com@other.example/path',
                    'https://xn--example.test', 'https://example.com:99999'):
            with self.subTest(url=url):
                score, risk, indicators = checker.detect_phishing_indicators(url, SENDER)
                self.assertEqual((score, risk), (2, 'Low'))
                self.assertIn('Potentially deceptive URL structure', indicators)

    def test_subject_is_analyzed(self):
        score, risk, _ = checker.detect_phishing_indicators('Hello', SENDER, 'Final warning')
        self.assertEqual((score, risk), (2, 'Low'))

    def test_maximum_score(self):
        self.assertEqual(checker.MAX_RISK_SCORE, 20)


class TestReports(unittest.TestCase):
    def test_terminal_sanitization(self):
        self.assertEqual(checker.safe_text(chr(27) + '[31mExample'), r'\u001b[31mExample')
        self.assertEqual(checker.safe_text('Hello\nWorld\t!'), 'Hello\nWorld\t!')

    def test_reports_for_all_risk_levels(self):
        for message, risk, score in [('Meeting on Monday.', 'Low', 0),
                                     ('Verify your account.', 'Moderate', 3),
                                     (PHISHING, 'High', 9)]:
            with self.subTest(risk=risk):
                report = checker.build_report(message, SENDER, SUBJECT)
                self.assertIn(f'Risk Score: {score}/20', report)
                self.assertIn(f'Risk Level: {risk}', report)
                self.assertIn('RECOMMENDATIONS', report)
                self.assertIn('The score is a heuristic, not a probability.', report)

    def test_print_report(self):
        with redirect_stdout(io.StringIO()) as out:
            checker.print_report('Hello', SENDER, SUBJECT)
        self.assertIn('PHISHING EMAIL CHECK REPORT', out.getvalue())

    def test_save_report_and_prevent_overwrite(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'report.txt'
            with patch('builtins.input', return_value=str(path.with_suffix(''))), redirect_stdout(io.StringIO()):
                checker.save_report(NORMAL, SENDER, SUBJECT)
            original = path.read_text(encoding='utf-8')
            self.assertIn('Risk Score: 0/20', original)
            with patch('builtins.input', return_value=str(path)), redirect_stdout(io.StringIO()) as out:
                checker.save_report(PHISHING, SENDER, SUBJECT)
            self.assertIn('already exists', out.getvalue())
            self.assertEqual(path.read_text(encoding='utf-8'), original)

    def test_invalid_report_names(self):
        for name, expected in [('', 'No file name entered.'),
                               ('report.pdf', 'Please use a .txt extension')]:
            with self.subTest(name=name), patch('builtins.input', return_value=name), redirect_stdout(io.StringIO()) as out:
                checker.save_report(NORMAL, SENDER, SUBJECT)
                self.assertIn(expected, out.getvalue())

    def test_report_write_failure(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'missing_directory' / 'report.txt'
            with patch('builtins.input', return_value=str(path)), redirect_stdout(io.StringIO()) as out:
                checker.save_report(NORMAL, SENDER, SUBJECT)
            self.assertIn('Could not save the report.', out.getvalue())


class TestMenu(unittest.TestCase):
    def test_manual_entry_clear_and_exit(self):
        choices = ['9', '3', '4', '1', 'END', '1', 'From: sender@example.com',
                   'Subject: Meeting', '', 'Meeting on Monday.', 'END', '3', '5', '3', '6']
        with patch('builtins.input', side_effect=choices), redirect_stdout(io.StringIO()) as out:
            checker.main()
        output = out.getvalue()
        for expected in ('Please choose a number from 1 to 6.', 'No email content entered.',
                         'Message added.', 'Risk Score: 0/20', 'Current message cleared.',
                         'Enter or load an email first.', 'Exiting Phishing Email Checker.'):
            self.assertIn(expected, output)

    def test_load_save_and_exit(self):
        with tempfile.TemporaryDirectory() as folder:
            email_path = Path(folder) / 'email.txt'
            email_path.write_text(NORMAL, encoding='utf-8')
            report_path = Path(folder) / 'report.txt'
            choices = ['2', str(Path(folder) / 'missing.txt'), '2', str(email_path),
                       '3', '4', str(report_path), '6']
            with patch('builtins.input', side_effect=choices), redirect_stdout(io.StringIO()) as out:
                checker.main()
            self.assertIn('File loaded successfully.', out.getvalue())
            self.assertIn('Report saved.', out.getvalue())
            self.assertTrue(report_path.is_file())


if __name__ == '__main__':
    unittest.main()
