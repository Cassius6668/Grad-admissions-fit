import copy
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / ".agents/skills/grad-admissions-fit/scripts/score.py"
FIXTURE = ROOT / "examples/georgia-tech.json"
SPEC = importlib.util.spec_from_file_location("fit_scorer", SCRIPT)
scorer = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(scorer)


class ScoringTests(unittest.TestCase):
    def setUp(self):
        self.case = json.loads(FIXTURE.read_text(encoding="utf-8"))
        self.program = self.case["programs"][0]

    def evaluated(self, index=0):
        return scorer.evaluate(self.case["programs"][index], self.case["sources"])

    def make_eligible(self):
        self.program["gates"][0].update(status="met", refs=["profile", "cseapply"])

    def benchmark(self, position="comparable", quality="detailed"):
        self.case["sources"]["cohort"] = {
            "kind": "official-cohort", "label": "Synthetic benchmark for regression only",
            "url": "https://example.org/test-only",
        }
        self.program["benchmark"].update(position=position, quality=quality, refs=["cohort", "profile"])

    def community(self):
        self.case["sources"]["post"] = {
            "kind": "community", "label": "Synthetic offer post", "url": "https://example.org/post",
        }

    def estimate(self, low=40, high=60):
        self.case["sources"]["rate"] = {
            "kind": "official-admit-rate", "label": "Synthetic rate anchor for regression only",
            "url": "https://example.org/rate",
        }
        self.program["admission_estimate"] = {
            "low": low, "high": high, "reason": "Synthetic judgment for regression only",
            "refs": ["profile", "rate"],
        }

    def outlook(self, tier="match", index=0):
        program = self.case["programs"][index]
        rule = next(ref for ref in program["gates"][0]["refs"] if ref != "profile")
        program["outlook"] = {
            "tier": tier, "reason": "Synthetic comparison of this program and applicant",
            "refs": ["profile", rule],
        }
        return rule

    def test_personal_estimate_is_optional_and_not_derived_from_fit(self):
        self.assertIsNone(self.evaluated()["admission_probability_percent"])
        self.make_eligible()
        self.benchmark()
        self.estimate()
        result = self.evaluated()
        self.assertEqual(result["admission_probability_percent"], {"low": 40, "high": 60})
        self.assertEqual(result["fit"]["low"], 81.25)

    def test_estimate_requires_verified_gates_and_anchor(self):
        self.benchmark()
        self.estimate()
        with self.assertRaisesRegex(ValueError, "verified eligibility"):
            self.evaluated()
        self.make_eligible()
        self.program["admission_estimate"]["refs"] = ["profile", "cohort"]
        with self.assertRaisesRegex(ValueError, "official admit-rate anchor"):
            self.evaluated()
        self.estimate(40, 45)
        with self.assertRaisesRegex(ValueError, "broad interval"):
            self.evaluated()

    def test_safety_needs_above_benchmark_and_supported_range(self):
        self.make_eligible()
        self.benchmark("above")
        self.assertEqual(self.evaluated()["tier"], "match")
        self.estimate(70, 85)
        self.assertEqual(self.evaluated()["tier"], "safety")
        self.benchmark()
        self.assertEqual(self.evaluated()["tier"], "match")

    def test_sparse_data_allows_match_and_personal_estimate(self):
        self.make_eligible()
        rule = self.outlook()
        self.program["admission_estimate"] = {
            "low": 35, "high": 65, "reason": "Synthetic low-confidence interval",
            "refs": ["profile", rule],
        }
        result = self.evaluated()
        self.assertEqual(result["tier"], "match")
        self.assertEqual(result["confidence"], "low")
        self.assertEqual(result["admission_probability_percent"], {"low": 35, "high": 65})

    def test_tiers_do_not_depend_on_sibling_programs(self):
        self.make_eligible()
        self.outlook()
        sibling = copy.deepcopy(self.program)
        sibling.update(id="second-route", name="Second route")
        self.case["programs"] = [self.program, sibling]
        self.assertEqual([p["tier"] for p in scorer.score(self.case)["programs"]], ["match", "match"])
        sibling["outlook"]["tier"] = "reach"
        self.assertEqual([p["tier"] for p in scorer.score(self.case)["programs"]], ["match", "reach"])
        self.program["outlook"]["tier"] = "reach"
        self.assertEqual([p["tier"] for p in scorer.score(self.case)["programs"]], ["reach", "reach"])

    def test_outlook_cannot_bypass_an_unresolved_or_unmet_gate(self):
        self.make_eligible()
        self.outlook()
        self.program["gates"][0]["status"] = "unknown"
        self.assertEqual(self.evaluated()["tier"], "eligibility-pending")
        self.program["gates"][0]["status"] = "unmet"
        self.assertEqual(self.evaluated()["tier"], "not-eligible")

    def test_outlook_needs_official_and_applicant_evidence(self):
        self.make_eligible()
        self.outlook()
        self.community()
        self.program["outlook"]["refs"] = ["profile", "post"]
        with self.assertRaisesRegex(ValueError, "outlook needs official program evidence"):
            self.evaluated()

    def test_sparse_evidence_does_not_support_safety(self):
        self.make_eligible()
        rule = self.outlook("safety")
        self.program["admission_estimate"] = {
            "low": 70, "high": 90, "reason": "Unsupported safety", "refs": ["profile", rule],
        }
        with self.assertRaisesRegex(ValueError, "safety needs"):
            self.evaluated()

    def test_demo_snapshot(self):
        programs = scorer.score(self.case)["programs"]
        self.assertEqual(
            [(x["id"], x["fit"]["low"], x["tier"]) for x in programs],
            [("gt-cse-atlanta-cse", 81.25, "eligibility-pending"),
             ("gt-msa-atlanta", 75, "eligibility-pending"),
             ("gt-or-atlanta", 61.25, "eligibility-pending")],
        )

    def test_reordering_does_not_change_results(self):
        expected = scorer.score(self.case)
        self.case["programs"].reverse()
        for program in self.case["programs"]:
            program["gates"].reverse()
            program["axes"] = dict(reversed(list(program["axes"].items())))
        self.assertEqual(scorer.score(self.case), expected)

    def test_fit_cannot_override_hard_gate(self):
        self.program["gates"][0].update(status="unmet", refs=["profile", "cseapply"])
        result = self.evaluated()
        self.assertEqual(result["fit"]["low"], 81.25)
        self.assertEqual(result["tier"], "not-eligible")
        self.assertEqual(result["unmet_gates"], ["English proficiency"])

    def test_unknown_axis_generates_interval(self):
        self.program["axes"]["academic"]["level"] = None
        self.assertEqual(self.evaluated()["fit"], {"low": 55, "high": 90})

    def test_missing_outlook_does_not_imply_match_or_reach(self):
        self.make_eligible()
        self.assertEqual(self.evaluated()["tier"], "assessment-pending")

    def test_match_needs_detailed_evidence_and_readiness(self):
        self.make_eligible()
        self.benchmark(quality="limited")
        self.assertEqual(self.evaluated()["tier"], "reach")
        self.program["benchmark"]["quality"] = "detailed"
        self.assertEqual(self.evaluated()["tier"], "match")
        self.program["axes"]["technical"]["level"] = 1
        self.assertEqual(self.evaluated()["tier"], "high-reach")

    def test_community_cannot_set_a_rating_or_benchmark(self):
        self.community()
        self.benchmark()
        self.program["benchmark"]["refs"] += ["post"]
        with self.assertRaisesRegex(ValueError, "community"):
            self.evaluated()
        self.program["benchmark"]["refs"].remove("post")
        self.program["axes"]["technical"]["refs"] += ["post"]
        with self.assertRaisesRegex(ValueError, "community"):
            self.evaluated()

    def test_appending_unused_community_source_is_a_noop(self):
        before = scorer.score(self.case)
        self.community()
        self.assertEqual(scorer.score(self.case), before)

    def test_unfounded_known_claim_rejected(self):
        self.program["benchmark"].update(position="comparable", refs=["profile", "cseapply"])
        with self.assertRaisesRegex(ValueError, "official cohort"):
            self.evaluated()
        self.program["gates"][0]["status"] = "unmet"
        with self.assertRaisesRegex(ValueError, "official rule"):
            self.evaluated()

    def test_duplicate_program_and_boolean_rating_rejected(self):
        self.case["programs"].append(copy.deepcopy(self.program))
        with self.assertRaisesRegex(ValueError, "duplicate program ID"):
            scorer.score(self.case)
        self.program["axes"]["academic"]["level"] = True
        with self.assertRaisesRegex(ValueError, "level must"):
            self.evaluated()

    def test_cli_output_and_invalid_input(self):
        run = subprocess.run([sys.executable, str(SCRIPT), str(FIXTURE)],
                             text=True, capture_output=True, check=True)
        self.assertEqual(json.loads(run.stdout), scorer.score(self.case))
        with tempfile.TemporaryDirectory() as tmp:
            malformed = Path(tmp) / "input.json"
            malformed.write_text('{"a": 1, "a": 2}', encoding="utf-8")
            run = subprocess.run([sys.executable, str(SCRIPT), str(malformed)], text=True, capture_output=True)
        self.assertEqual(run.returncode, 2)
        self.assertIn("duplicate JSON key", run.stderr)


if __name__ == "__main__":
    unittest.main()
