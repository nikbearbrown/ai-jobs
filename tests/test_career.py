import copy
from pathlib import Path
import unittest

from aijobs import career

EXAMPLES = Path(__file__).resolve().parents[1] / "docs/examples"


class Career(unittest.TestCase):
    def setUp(self):
        self.profile = career.read(EXAMPLES / "career-profile.json")
        self.job = career.read(EXAMPLES / "job-requirements.json")

    def test_gap(self):
        result = career.compare(self.profile, self.job)["results"]
        self.assertEqual([r["status"] for r in result], [
            "documented_match", "needs_duration_evidence", "unreviewed_evidence",
            "context_only", "not_documented"])

    def test_select_requires_confirmed_exact_evidence(self):
        original = copy.deepcopy(self.profile)
        self.assertEqual([r["id"] for r in career.select(self.profile, self.job)["facts"]], ["c1"])
        self.assertEqual(self.profile, original)

    def test_unresolved_provenance(self):
        self.profile["claims"][0]["evidence"][0]["source_id"] = "missing"
        with self.assertRaisesRegex(ValueError, "unresolved"):
            career.validate(self.profile)

    def test_related_or_rejected_is_not_a_match(self):
        self.profile["claims"][0]["review"] = "rejected"
        self.profile["claims"][1]["key"] = "data analysis"
        result = career.compare(self.profile, self.job)["results"]
        self.assertEqual([r["status"] for r in result[:2]], ["not_documented", "not_documented"])

    def test_alternatives_are_not_simplified(self):
        self.job["requirements"][0]["alternatives"] = ["education", "experience"]
        with self.assertRaisesRegex(ValueError, "alternative requirements"):
            career.compare(self.profile, self.job)
