"""Exercise the installed helper as a CLI using a disposable home directory."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

HELPER = Path(__file__).resolve().parents[1] / "skills/ask-better/scripts/profile.py"


class ProfileTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.profile = self.home / ".ask-better/profile.json"
        self.env = dict(os.environ, HOME=tmp.name, USERPROFILE=tmp.name)
        probe = subprocess.check_output(
            [sys.executable, "-X", "utf8", "-c", "from pathlib import Path; print(Path.home())"],
            env=self.env, encoding="utf8"
        )
        self.assertEqual(Path(probe.strip()), self.home)

    def cli(self, *args, data=None, error=False):
        proc = subprocess.run(
            [sys.executable, "-X", "utf8", str(HELPER), *args],
            input=json.dumps(data, ensure_ascii=False) if data is not None else "",
            env=self.env, cwd=self.home, capture_output=True, encoding="utf8", timeout=20,
        )
        if error:
            self.assertNotEqual(proc.returncode, 0)
            self.assertNotIn("Traceback", proc.stderr)
            return
        self.assertEqual(proc.returncode, 0, proc.stderr)
        return json.loads(proc.stdout)

    def put(self, source="requested", text="先让我试一道题", kind="preference", error=False):
        return self.cli("put", data=dict(kind=kind, topic="practice", text=text, source=source),
                        error=error)

    def test_fresh_profile_is_off_and_read_does_not_create_storage(self):
        self.assertEqual(self.cli("recall"), {"mode": "off", "entries": []})
        self.assertFalse(self.profile.parent.exists())
        self.put(error=True)
        self.assertFalse(self.profile.exists())

    def test_manual_saves_only_on_request(self):
        self.cli("mode", "manual")
        self.put(source="stated", error=True)
        self.put(source="confirmed", error=True)
        self.put()
        self.assertEqual(self.cli("recall")["entries"][0]["text"], "先让我试一道题")

    def test_auto_updates_a_topic_without_duplicates(self):
        self.cli("mode", "auto")
        first = self.put(source="stated", kind="progress", text="Lesson 1")
        self.assertEqual(self.put("stated", "Lesson 1", "progress")["action"], "unchanged")
        latest = self.put("stated", "Lesson 2", "progress")
        self.assertEqual(latest["id"], first["id"])
        self.assertEqual([e["text"] for e in self.cli("recall")["entries"]], ["Lesson 2"])

    def test_unconfirmed_reminders_and_unknown_sources_are_rejected(self):
        self.cli("mode", "auto")
        self.put(source="stated", kind="reminder", error=True)
        self.put(source="guessed", error=True)
        self.put(source="confirmed", kind="reminder")
        self.assertEqual(len(self.cli("show")["entries"]), 1)

    def test_pause_hides_data_and_blocks_changes_but_allows_deletion(self):
        self.cli("mode", "manual")
        saved = self.put()
        self.cli("mode", "off")
        self.assertEqual(self.cli("recall")["entries"], [])
        self.put(error=True)
        self.assertEqual(self.cli("show")["entries"][0]["id"], saved["id"])
        self.cli("forget", "missing", error=True)
        self.cli("forget", saved["id"])
        self.cli("mode", "manual")
        self.assertEqual(self.cli("recall")["entries"], [])

    def test_clear_preserves_mode(self):
        self.cli("mode", "auto")
        self.put()
        self.put(kind="progress")
        self.cli("clear")
        self.assertEqual(self.cli("show"), {"version": 1, "mode": "auto", "entries": []})

    def test_bad_inputs_leave_existing_profile_untouched(self):
        self.cli("mode", "manual")
        self.put()
        before = self.profile.read_bytes()
        for value in ["", "a\nb", "x" * 161]:
            self.put(text=value, error=True)
        self.cli("put", data={"transcript": "raw"}, error=True)
        self.assertEqual(self.profile.read_bytes(), before)

    def test_corrupt_file_is_not_replaced(self):
        self.profile.parent.mkdir()
        self.profile.write_bytes(b"{bad")
        self.cli("mode", "manual", error=True)
        self.assertEqual(self.profile.read_bytes(), b"{bad")
