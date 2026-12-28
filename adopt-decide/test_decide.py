#!/usr/bin/env python3
"""Checks for decide.py. One command, no key, no network: python3 test_decide.py"""

import copy
import json
import os
import subprocess
import sys
import unittest

import decide

HERE = os.path.dirname(os.path.abspath(__file__))


def example(name):
    with open(os.path.join(HERE, "examples", name)) as handle:
        return json.load(handle)


def base():
    return {
        "job": "a job",
        "currency": "INR",
        "window_weeks": 4,
        "units_per_week": 400,
        "loaded_hourly_cost": 900,
        "before": {"minutes_per_unit": 6, "review_minutes_per_unit": 1,
                   "escaped_defects_per_100": 2.0},
        "after": {"adoption": 0.6, "minutes_per_unit": 1.5,
                  "review_minutes_per_unit": 3, "escaped_defects_per_100": 2.0},
        "cost_per_month": 20000,
        "tolerance_defects_per_100": 0.5,
        "uncertain": {},
    }


class Verdicts(unittest.TestCase):
    def test_a_case_whose_sign_turns_on_one_input_is_undecided(self):
        result = decide.decide(example("triage.json"))
        self.assertEqual(result["verdict"], "undecided")
        named = [f["input"] for f in result["flip_points"] if f["inside_range"]]
        self.assertIn("after.review_minutes_per_unit", named)

    def test_a_case_negative_at_its_best_end_is_killed(self):
        self.assertEqual(decide.decide(example("assistant-kill.json"))["verdict"], "kill")

    def test_a_case_positive_across_its_range_with_low_coverage_is_scaled(self):
        self.assertEqual(decide.decide(example("scale.json"))["verdict"], "scale")

    def test_a_case_positive_at_full_coverage_is_kept(self):
        sheet = base()
        sheet["after"]["adoption"] = 0.95
        self.assertEqual(decide.decide(sheet)["verdict"], "keep")

    def test_nothing_moved_stops_before_the_money_is_weighed(self):
        sheet = base()
        sheet["after"]["minutes_per_unit"] = 5.5  # 5.5 + 3 = 8.5 against 7 before
        result = decide.decide(sheet)
        self.assertEqual(result["verdict"], "stop")
        self.assertIn("nothing moved", result["reason"])

    def test_rising_defects_stop_a_case_that_pays(self):
        sheet = base()
        sheet["after"]["escaped_defects_per_100"] = 3.0
        sheet["tolerance_defects_per_100"] = 0.5
        sheet["cost_per_escaped_defect"] = 1000
        result = decide.decide(sheet)
        self.assertEqual(result["verdict"], "stop")
        self.assertGreater(result["numbers"]["net_per_month"], 0)
        self.assertIn("defects rose", result["reason"])


class MoreThanOneRule(unittest.TestCase):
    def test_a_case_with_two_failures_reports_both(self):
        sheet = base()
        sheet["after"]["minutes_per_unit"] = 5.5   # no time removed
        sheet["after"]["escaped_defects_per_100"] = 3.0  # and defects rose
        sheet["cost_per_escaped_defect"] = 1000
        result = decide.decide(sheet)
        self.assertEqual(result["verdict"], "stop")
        self.assertIn("nothing moved", result["reason"])
        self.assertTrue(any("defects rose" in other["reason"] for other in result["also_fired"]))

    def test_a_case_that_pays_by_shipping_defects_says_the_money_would_have_said_keep(self):
        sheet = base()
        sheet["after"]["escaped_defects_per_100"] = 3.0
        sheet["cost_per_escaped_defect"] = 1000
        result = decide.decide(sheet)
        self.assertEqual(result["verdict"], "stop")
        self.assertTrue(any(other["verdict"] in ("keep", "scale") for other in result["also_fired"]))

    def test_a_clean_case_carries_no_second_finding(self):
        sheet = base()
        sheet["after"]["adoption"] = 0.95
        self.assertEqual(decide.decide(sheet)["also_fired"], [])


class Refusals(unittest.TestCase):
    def test_a_missing_input_refuses_and_names_it(self):
        result = decide.decide(example("missing.json"))
        self.assertEqual(result["status"], "refused")
        names = [item["input"] for item in result["missing"]]
        self.assertIn("after.review_minutes_per_unit", names)

    def test_a_rising_defect_rate_makes_its_cost_required(self):
        result = decide.decide(example("missing.json"))
        names = [item["input"] for item in result["missing"]]
        self.assertIn("cost_per_escaped_defect", names)

    def test_a_defect_cost_is_not_required_when_defects_do_not_rise(self):
        sheet = base()
        sheet["after"]["escaped_defects_per_100"] = 1.0
        self.assertEqual(decide.decide(sheet)["status"], "verdict")

    def test_no_adoption_refuses_instead_of_killing(self):
        sheet = base()
        sheet["after"]["adoption"] = 0
        result = decide.decide(sheet)
        self.assertEqual(result["status"], "refused")
        self.assertIn("below the", result["note"])

    def test_thin_adoption_refuses_rather_than_pricing_one_week(self):
        sheet = base()
        sheet["after"]["adoption"] = 0.05
        self.assertEqual(decide.decide(sheet)["status"], "refused")

    def test_the_adoption_floor_is_the_sheets_to_set(self):
        sheet = base()
        sheet["after"]["adoption"] = 0.05
        sheet["adoption_floor"] = 0.02
        self.assertEqual(decide.decide(sheet)["status"], "verdict")

    def test_an_impossible_adoption_is_invalid_not_clamped(self):
        sheet = base()
        sheet["after"]["adoption"] = 1.5
        result = decide.decide(sheet)
        self.assertEqual(result["status"], "invalid")
        self.assertTrue(any("adoption" in e for e in result["errors"]))

    def test_a_misspelled_input_is_an_error_not_a_zero(self):
        sheet = base()
        sheet["after"]["review_minute_per_unit"] = 3
        result = decide.decide(sheet)
        self.assertEqual(result["status"], "invalid")
        self.assertTrue(any("review_minute_per_unit" in e for e in result["errors"]))


class Arithmetic(unittest.TestCase):
    def test_the_flip_point_is_where_net_reaches_zero(self):
        sheet = example("scale.json")
        result = decide.decide(sheet)
        flip = [f for f in result["flip_points"] if f["input"] == "after.adoption"][0]
        units, delta, rate = 800, 5.5, 700
        per_unit_adoption = units * delta / 60.0 * decide.WEEKS_PER_MONTH * rate
        self.assertAlmostEqual(flip["at"], 25000 / per_unit_adoption, places=3)

    def test_a_defect_cost_comes_out_of_the_net(self):
        sheet = base()
        sheet["after"]["escaped_defects_per_100"] = 3.0
        sheet["tolerance_defects_per_100"] = 5.0
        sheet["cost_per_escaped_defect"] = 0
        without = decide.decide(sheet)["numbers"]["net_per_month"]
        sheet["cost_per_escaped_defect"] = 2000
        with_cost = decide.decide(sheet)["numbers"]["net_per_month"]
        self.assertGreater(without - with_cost, 0)
        # 1 extra defect per 100 units, 400 units a week, 60% adoption, one month
        expected = 1 / 100.0 * 400 * 0.6 * decide.WEEKS_PER_MONTH * 2000
        self.assertAlmostEqual(without - with_cost, expected, places=6)

    def test_review_time_is_reported_as_a_share_of_what_is_left(self):
        sheet = base()
        sheet["after"]["minutes_per_unit"] = 1.5
        sheet["after"]["review_minutes_per_unit"] = 4.5
        result = decide.decide(sheet)
        self.assertAlmostEqual(result["review_share_of_after_time"], 0.75, places=6)

    def test_the_range_is_the_one_at_a_time_extremes(self):
        sheet = base()
        sheet["uncertain"] = {"after.adoption": [0.4, 0.8]}
        result = decide.decide(sheet)
        mid = result["numbers"]["net_per_month"]
        self.assertLess(result["range"]["low"], mid)
        self.assertGreater(result["range"]["high"], mid)


class Command(unittest.TestCase):
    def run_cli(self, name):
        path = os.path.join(HERE, "examples", name)
        return subprocess.run([sys.executable, os.path.join(HERE, "decide.py"), path],
                              capture_output=True, text=True)

    def test_a_verdict_exits_zero(self):
        done = self.run_cli("triage.json")
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertIn("verdict: UNDECIDED", done.stdout)

    def test_a_refusal_exits_three(self):
        done = self.run_cli("missing.json")
        self.assertEqual(done.returncode, 3)
        self.assertIn("no verdict", done.stdout)

    def test_json_carries_the_same_verdict(self):
        path = os.path.join(HERE, "examples", "assistant-kill.json")
        done = subprocess.run([sys.executable, os.path.join(HERE, "decide.py"), path, "--json"],
                              capture_output=True, text=True)
        self.assertEqual(json.loads(done.stdout)["verdict"], "kill")


if __name__ == "__main__":
    unittest.main(verbosity=1)
