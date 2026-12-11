import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / ".agents/skills/grad-admissions-fit/scripts/compare.py"
FIXTURE = ROOT / "examples/georgia-tech.json"


class SnapshotTests(unittest.TestCase):
    def setUp(self):
        self.old = json.loads(FIXTURE.read_text(encoding="utf-8"))
        self.new = copy.deepcopy(self.old)

    def compare(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            prior, current = folder / "prior.json", folder / "current.json"
            prior.write_text(json.dumps(self.old), encoding="utf-8")
            current.write_text(json.dumps(self.new), encoding="utf-8")
            return subprocess.run([sys.executable, str(SCRIPT), str(prior), str(current)],
                                  capture_output=True, text=True)

    def test_basis_change_is_explained(self):
        self.new["as_of"] = "2026-12-08"
        self.new["programs"][0]["gates"][0].update(
            status="met", reason="APPROVAL-PRIVATE-MATERIAL", refs=["profile", "cseapply"])
        self.new["sources"]["profile"]["label"] += " PRIVATE-APPLICANT-NOTE"
        run = self.compare()
        self.assertEqual(run.returncode, 0, run.stderr)
        result = json.loads(run.stdout)
        self.assertEqual(result["changed_sources"], ["profile"])
        self.assertNotIn("PRIVATE", run.stdout)
        change = result["program_changes"][0]
        self.assertEqual(change["input_fields_changed"], {"gates": ["English proficiency"]})
        self.assertEqual(change["before"]["tier"], "eligibility-pending")
        self.assertEqual(change["after"]["tier"], "assessment-pending")
        self.assertEqual(change["before"]["fit"], change["after"]["fit"])

    def test_reordering_has_no_difference(self):
        self.new["programs"].reverse()
        for program in self.new["programs"]:
            program["gates"].reverse()
            for gate in program["gates"]:
                gate["refs"].reverse()
        run = self.compare()
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(json.loads(run.stdout)["program_changes"], [])

    def test_reports_removed_routes(self):
        removed = self.new["programs"].pop()
        self.assertEqual(json.loads(self.compare().stdout)["removed_programs"], [removed["id"]])

    def test_tracks_changes_to_the_estimate(self):
        for case in (self.old, self.new):
            case["sources"].update({
                "cohort": {"kind": "official-cohort", "label": "Synthetic cohort",
                           "url": "https://example.org/cohort"},
                "rate": {"kind": "official-admit-rate", "label": "Synthetic rate",
                         "url": "https://example.org/rate"},
            })
            program = case["programs"][0]
            program["gates"][0].update(status="met", refs=["profile", "cseapply"])
            program["benchmark"].update(position="below", quality="detailed",
                                        refs=["profile", "cohort"])
        self.new["programs"][0]["admission_estimate"] = {
            "low": 20, "high": 40, "reason": "Synthetic estimate", "refs": ["profile", "rate"],
        }
        run = self.compare()
        self.assertEqual(run.returncode, 0, run.stderr)
        change = json.loads(run.stdout)["program_changes"][0]
        self.assertEqual(change["input_fields_changed"], {"admission_estimate": ["range"]})
        self.assertIsNone(change["before"]["admission_probability_percent"])
        self.assertEqual(change["after"]["admission_probability_percent"], {"low": 20, "high": 40})

    def test_tracks_program_specific_outlook(self):
        for case in (self.old, self.new):
            case["programs"][0]["gates"][0].update(status="met", refs=["profile", "cseapply"])
        self.new["programs"][0]["outlook"] = {
            "tier": "match", "reason": "Synthetic comparison", "refs": ["profile", "cseapply"],
        }
        run = self.compare()
        self.assertEqual(run.returncode, 0, run.stderr)
        change = json.loads(run.stdout)["program_changes"][0]
        self.assertEqual(change["input_fields_changed"], {"outlook": ["tier"]})
        self.assertEqual(change["before"]["tier"], "assessment-pending")
        self.assertEqual(change["after"]["tier"], "match")

    def test_different_intakes_are_not_compared(self):
        self.new["intake"] = "Spring 2028"
        run = self.compare()
        self.assertEqual(run.returncode, 2)
        self.assertIn("intake must match", run.stderr)
