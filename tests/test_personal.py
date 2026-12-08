import datetime as dt
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch

from aijobs import personal as p


def sample(payload, provider="greenhouse"):
    if provider == "greenhouse":
        return {"jobs": payload}
    return payload


ONE = {"id": 1, "title": "Data Engineer", "absolute_url": "https://example.org/jobs/1",
       "content": "DO NOT SAVE raw ad text"}
BOARD = {"company_id": "demo", "company": "Demo", "provider": "greenhouse", "slug": "demo",
         "evidence_url": "https://example.org/careers", "approved": True}


class Personal(unittest.TestCase):
    def test_collect_merge_and_digest(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            p.dump(root / "watchlist.json", {"boards": [BOARD, {**BOARD, "slug": "other"}],
                                            "title_contains": ["data"]})
            now = dt.datetime(2026, 12, 8, tzinfo=dt.timezone.utc)
            def initial(url, **_):
                return 200, sample([ONE] if url.endswith("/demo/jobs") else [])
            first = p.collect(root, now, initial)
            self.assertIn("Baseline: 1", p.preview(first))
            self.assertNotIn("DO NOT SAVE", (root / "data/current.jsonl").read_text())
            def outage(url, **_):
                return (200, {"unexpected": []}) if url.endswith("/demo/jobs") else (200, sample([]))
            second = p.collect(root, now + dt.timedelta(days=1), outage)
            self.assertEqual((second["open"], second["boards_read"], second["missing_from_board"]), (1, 1, 0))
            third = p.collect(root, now + dt.timedelta(days=2), lambda *a, **k: (200, sample([])))
            self.assertEqual((third["open"], third["missing_from_board"]), (0, 1))
            saved = (root / "data/current.jsonl").read_bytes()
            with self.assertRaisesRegex(ValueError, "No boards"):
                p.collect(root, now + dt.timedelta(days=3), lambda *a, **k: (429, None))
            self.assertEqual(saved, (root / "data/current.jsonl").read_bytes())

    def test_no_automatic_board_activation(self):
        for row in ({**BOARD, "approved": False}, {**BOARD, "slug": "../private"},
                    {**BOARD, "provider": "arbitrary"}, {**BOARD, "evidence_url": "file:///etc/hosts"}):
            with self.assertRaises(ValueError):
                p.load_boards({"boards": [row]})

    def test_invalid_row_blocks_board(self):
        b = p.load_boards({"boards": [BOARD]})[0]
        for records in ([ONE, ONE], [{**ONE, "absolute_url": "http://example.org/jobs/1"}], [{"title": "Invalid"}]):
            self.assertFalse(p.fetch(b, "2026-12-08", "now", lambda *a, **k: (200, sample(records)))[1])

    @patch("aijobs.personal.subprocess.check_output")
    @patch("aijobs.personal.git")
    def test_private_destination(self, git, gh):
        root = Path("/tmp/dummy").resolve()
        git.side_effect = ["git@github.com:learner/private-search.git", str(root)]
        gh.return_value = json.dumps({"visibility": "PUBLIC", "nameWithOwner": "learner/private-search"})
        with self.assertRaisesRegex(ValueError, "private"):
            p.verified_private(root)
        git.side_effect = ["https://github.com/learner/private-search.git", str(root)]
        gh.return_value = json.dumps({"visibility": "PRIVATE", "nameWithOwner": "learner/private-search"})
        self.assertEqual(p.verified_private(root), "learner/private-search")

    @patch("aijobs.personal.urllib.request.build_opener")
    def test_webhooks(self, opener):
        for channel, url, status, body in (
            ("slack", "https://hooks.slack.com/services/X/Y/Z", 200, b"ok"),
            ("discord", "https://discord.com/api/webhooks/1/demo", 204, b""),
        ):
            handler = opener.return_value.open.return_value.__enter__.return_value
            handler.status, handler.read.return_value = status, body
            p.deliver(channel, "count only", {"AIJOBS_" + channel.upper() + "_WEBHOOK": url})
            payload = json.loads(opener.return_value.open.call_args.args[0].data)
            self.assertIn("count only", payload.values())
        with self.assertRaises(ValueError):
            p.deliver("slack", "count only", {"AIJOBS_SLACK_WEBHOOK": "https://hooks.slack.com.example.org/services/X"})

    @patch("aijobs.personal.smtplib.SMTP_SSL")
    def test_email(self, smtp):
        s = smtp.return_value.__enter__.return_value
        s.send_message.return_value = {}
        p.deliver("email", "count only", {"AIJOBS_SMTP_FROM": "me@example.org", "AIJOBS_SMTP_TO": "me@example.org",
                  "AIJOBS_SMTP_HOST": "smtp.example.org", "AIJOBS_SMTP_USER": "demo", "AIJOBS_SMTP_PASSWORD": "dummy"})
        self.assertEqual(s.send_message.call_args.args[0].get_content().strip(), "count only")

    def test_cli_help(self):
        r = subprocess.run([sys.executable, "-m", "aijobs.personal", "--help"], capture_output=True, check=True)
        self.assertIn(b"--notify", r.stdout)
