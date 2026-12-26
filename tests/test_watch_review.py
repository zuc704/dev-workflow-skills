"""Exercise the read-only watcher against synthetic GitHub responses."""

import json
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/ship-pr/scripts"))
import watch_review as watcher


class WatchTest(unittest.TestCase):
    def setUp(self):
        self.head = "a" * 40
        self.start = "2025-01-01T12:00:00Z"
        self.bot = {"login": "chatgpt-codex-connector[bot]"}
        self.entry = {"html_url": "https://example.org/review", "user": self.bot,
                      "created_at": self.start, "body": "Review response"}
        self.review = dict(self.entry, submitted_at=self.start, commit_id=self.head,
                           state="COMMENTED")

    def run_once(self, reviews=(), comments=(), head=None):
        pages = {"pulls/7": {"head": {"sha": head or self.head}},
                 "pulls/7/reviews": [[], reviews], "issues/7/comments": [comments]}

        def fake_gh(args, **kwargs):
            self.assertEqual(args[:2], ["gh", "api"])
            route = args[2].split("?")[0].removeprefix("repos/demo/sample/")
            return json.dumps(pages[route])

        with patch.object(subprocess, "check_output", side_effect=fake_gh):
            return watcher.observe("demo/sample", 7, self.head, self.start, "chatgpt-codex-connector")

    def test_paginated_review_wins_over_progress_comment(self):
        self.assertEqual(self.run_once([self.review], [self.entry]),
                         ("review", self.review["html_url"]))

    def test_unrelated_reviews(self):
        self.assertIsNone(self.run_once([
            dict(self.review, user={"login": "someone-else"}),
            dict(self.review, submitted_at="2024-12-31T23:59:59Z"),
            dict(self.review, commit_id="b" * 40),
            dict(self.review, state="DISMISSED"),
        ]))

    def test_running_summary_is_pending(self):
        running = dict(self.entry, body="<!-- codex-pull-request-review-summary --> Running")
        self.assertIsNone(self.run_once(comments=[running]))

    def test_plain_comment_requires_inspection(self):
        for body in ("Review limit reached", "Codex Review: found an issue",
                     "<!-- codex-pull-request-review-summary --> Completed"):
            with self.subTest(body=body):
                self.assertEqual(self.run_once(comments=[dict(self.entry, body=body)]),
                                 ("reply", self.entry["html_url"]))

    def test_changed_head_is_reported(self):
        self.assertEqual(self.run_once([self.review], head="c" * 40), ("changed", "c" * 40))

    def test_no_response_is_pending(self):
        self.assertIsNone(self.run_once())

    def test_edited_summary_and_stale_plain_comment(self):
        old = dict(self.entry, created_at="2024-01-01T12:00:00Z", updated_at=self.start)
        self.assertIsNone(self.run_once(comments=[old]))
        summary = dict(old, body='<!-- codex-review-state:v1 {"status":"completed"} -->')
        self.assertEqual(self.run_once(comments=[summary]), ("reply", old["html_url"]))

    def test_copilot_is_a_separate_reviewer(self):
        name = "copilot-pull-request-reviewer"
        review = dict(self.review, user={"login": name + "[bot]"})
        self.assertIsNone(self.run_once([review]))
        with patch.object(watcher, "read", side_effect=[{"head": {"sha": self.head}}, [review]]):
            self.assertEqual(watcher.observe("demo/sample", 7, self.head, self.start, name),
                             ("review", review["html_url"]))

    def test_cli_timeout_is_distinct_from_api_failure(self):
        args = ["demo/sample", "7", self.head, self.start, "--timeout", "0"]
        with patch.object(watcher, "observe", return_value=None), patch("sys.stdout"):
            self.assertEqual(watcher.main(args), 2)
        error = subprocess.CalledProcessError(1, "gh")
        with patch.object(watcher, "observe", side_effect=error), patch("sys.stderr"):
            self.assertEqual(watcher.main(args), 1)
