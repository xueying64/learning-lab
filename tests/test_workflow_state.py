"""Behavioral checks use isolated local fixtures; never access Notion/GitHub."""

from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
import importlib.util
import json
import os
from pathlib import Path
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILLS = Path(os.environ.get("LEARNING_LAB_SKILL_ROOT", ROOT / ".agents" / "skills"))


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    loaded = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(loaded)
    return loaded


session = module("session", SKILLS / "learning-lab/scripts/session.py")
candidates = module("candidates", SKILLS / "workflow-review/scripts/candidates.py")
PAGE = "https://www.notion.so/123456781234123412341234567890ab"


def proposal():
    return {
        "summary": "Fixture: user-reported LeetCode practice, no repository activity required",
        "side_topics": [{"topic": "Unrelated setup", "disposition": "omit", "reason": "Outside intention"}],
        "operations": [{"id": "main-log", "kind": "create", "database": "learning_log",
                        "properties": {"Entry": "Fixture reflection", "Activity": "Practice"},
                        "content": "A fixture explanation; not a live learning record."}],
    }


class SessionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / "specifications").mkdir()
        (self.root / "specifications/test.md").write_text("Test fixture specification\n")
        self.journal = session.Journal(self.root)
        self.sid = self.journal.start("Fixture intention", "specifications/test.md")["session_id"]

    def approved(self, draft=None):
        state = self.journal.draft(self.sid, draft or proposal())
        return self.journal.approve(self.sid, state["revision"], "TEST FIXTURE approval; not user consent")

    def test_unapproved_draft_cannot_begin_or_plan(self):
        self.journal.draft(self.sid, proposal())
        for fn in (lambda: self.journal.plan(self.sid), lambda: self.journal.begin(self.sid, "main-log")):
            with self.assertRaisesRegex(ValueError, "approval"):
                fn()

    def test_changed_content_invalidates_approval_and_stale_hash(self):
        old = self.approved()["revision"]
        changed = proposal()
        changed["operations"][0]["content"] = "Different learning claim"
        state = self.journal.draft(self.sid, changed)
        self.assertIsNone(state["approval"])
        with self.assertRaises(ValueError):
            self.journal.approve(self.sid, old, "TEST FIXTURE")
        with self.assertRaises(ValueError):
            self.journal.begin(self.sid, "main-log")

    def test_side_topic_change_invalidates_approval(self):
        self.approved()
        changed = proposal()
        changed["side_topics"][0]["disposition"] = "include"
        self.assertIsNone(self.journal.draft(self.sid, changed)["approval"])

    def test_identical_draft_retains_approval(self):
        approved = self.approved()["approval"]
        self.assertEqual(self.journal.draft(self.sid, proposal())["approval"], approved)

    def test_external_practice_has_stable_remote_identity(self):
        state = self.approved()
        operation = state["draft"]["operations"][0]
        self.assertEqual(operation["properties"]["Session ID"], f"{self.sid}:main-log")
        self.assertNotIn("Builds", operation["properties"])
        self.assertFalse((self.root / "practice").exists())
        self.assertIn(operation["properties"]["Session ID"], session.render(state))

    def test_multiple_logs_have_distinct_identities(self):
        draft = proposal()
        other = deepcopy(draft["operations"][0])
        other["id"] = "side-log"
        draft["operations"].append(other)
        state = self.approved(draft)
        ids = [op["properties"]["Session ID"] for op in state["draft"]["operations"]]
        self.assertEqual(len(set(ids)), 2)
        with self.assertRaises(ValueError):
            self.journal.begin(self.sid, "side-log")

    def test_interrupted_remote_success_reconciles_without_duplicate_create(self):
        self.approved()
        op = self.journal.begin(self.sid, "main-log")
        fake_remote = {op["properties"]["Session ID"]: PAGE}  # Remote success, local receipt lost.
        resumed = session.Journal(self.root)
        self.assertEqual(resumed.plan(self.sid)["operations"][0]["journal"]["status"], "pending")
        with self.assertRaisesRegex(ValueError, "Pending"):
            resumed.begin(self.sid, "main-log")
        resumed.resolve(self.sid, "main-log", "applied", fake_remote[op["properties"]["Session ID"]], "Fixture lookup confirms exact match")
        self.assertEqual(resumed.plan(self.sid)["operations"], [])
        self.assertEqual(resumed.status(self.sid)["status"], "synced")
        with self.assertRaises(ValueError):
            resumed.begin(self.sid, "main-log")
        self.assertEqual(len(fake_remote), 1)

    def test_known_prewrite_failure_can_resume_but_cannot_rewrite_draft(self):
        self.approved()
        self.journal.begin(self.sid, "main-log")
        self.journal.resolve(self.sid, "main-log", "not-applied", "", "Fixture request rejected before mutation")
        with self.assertRaisesRegex(ValueError, "frozen"):
            self.journal.draft(self.sid, proposal())
        self.journal.begin(self.sid, "main-log")

    def test_invalid_receipt_keeps_intent_pending(self):
        self.approved()
        self.journal.begin(self.sid, "main-log")
        with self.assertRaises(ValueError):
            self.journal.resolve(self.sid, "main-log", "applied", "https://example.com", "Fixture")
        self.assertEqual(self.journal.status(self.sid)["operations"]["main-log"]["status"], "pending")

    def test_local_draft_tampering_is_detected(self):
        self.approved()
        path = self.journal.path(self.sid)
        state = json.loads(path.read_text())
        state["draft"]["summary"] = "Changed outside journal"
        path.write_text(json.dumps(state))
        with self.assertRaisesRegex(ValueError, "outside"):
            self.journal.plan(self.sid)

    def test_concurrent_begin_has_only_one_winner(self):
        self.approved()
        def begin(_):
            try:
                session.Journal(self.root).begin(self.sid, "main-log")
                return True
            except ValueError:
                return False
        with ThreadPoolExecutor(max_workers=2) as pool:
            self.assertEqual(sum(pool.map(begin, range(2))), 1)

    def test_duplicate_ids_and_unrecoverable_secondary_create_rejected(self):
        draft = proposal()
        draft["operations"].append(deepcopy(draft["operations"][0]))
        with self.assertRaises(ValueError):
            self.journal.draft(self.sid, draft)
        draft = proposal()
        draft["operations"][0].update(database="practice", properties={"Exercise": "Example"})
        with self.assertRaisesRegex(ValueError, "reconciliation"):
            self.journal.draft(self.sid, draft)

    def test_specification_cannot_escape_repository(self):
        with self.assertRaisesRegex(ValueError, "specification"):
            self.journal.start("Fixture", "../outside.md")


class CandidateTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.register = candidates.Register(self.temp.name)

    def observe(self, evidence="session-a: actual instruction", material=False):
        return self.register.observe("runner", "Resumable runner", "skill", evidence, material)

    def test_duplicate_evidence_does_not_revive_dismissal(self):
        self.observe()
        self.register.decide("runner", "dismissed", "Fixture user decision")
        candidate = self.observe(material=True)
        self.assertEqual(len(candidate["evidence"]), 1)
        self.assertEqual(self.register.list(), [])

    def test_new_evidence_requires_material_change_to_resurface(self):
        self.observe()
        self.register.decide("runner", "dismissed", "Fixture decision")
        self.observe("session-b: repetition alone")
        self.assertEqual(self.register.list(), [])
        self.observe("session-c: changed execution requirement", material=True)
        candidate = self.register.list()[0]
        self.assertEqual(candidate["status"], "dismissed")
        self.assertTrue(candidate["reconsider"])
        self.assertEqual(len(candidate["history"]), 1)

    def test_covered_instruction_not_proposed_again(self):
        self.register.observe("log-review", "Review log before sync", "existing-skill", "user instruction")
        self.register.decide("log-review", "covered", "learning-lab/SKILL.md mandatory review")
        self.assertEqual(self.register.list(), [])
        self.assertEqual(self.register.list(True)[0]["status"], "covered")

    def test_decision_history_and_accepted_candidate_preserved(self):
        self.observe()
        self.register.decide("runner", "deferred", "Fixture later")
        self.observe("session-b: changed need", True)
        self.register.decide("runner", "accepted", "Fixture implement")
        candidate = self.observe("session-c: another need", True)
        self.assertFalse(candidate["reconsider"])
        self.assertEqual(len(candidate["history"]), 2)
        self.assertEqual(self.register.list(), [])

    def test_id_cannot_silently_change_meaning(self):
        self.observe()
        with self.assertRaises(ValueError):
            self.register.observe("runner", "Different workflow", "agents", "some evidence")


if __name__ == "__main__":
    unittest.main()
