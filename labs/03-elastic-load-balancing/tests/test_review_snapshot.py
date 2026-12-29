"""Synthetic inputs for the offline snapshot reviewer."""

import json
from pathlib import Path
import sys
import unittest

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))
from review_snapshot import summarize


class SnapshotTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((SCRIPTS / "example.json").read_text(encoding="utf-8"))

    def test_healthy_targets_do_not_imply_group_membership(self):
        report = summarize(self.data)
        self.assertEqual(report["states"], {"healthy": 2})
        self.assertEqual(report["healthy_zones"], ["zone-a"])
        self.assertEqual(report["capacity_shortfall"], 2)

    def test_distinct_zones_and_fulfilled_capacity(self):
        self.data["targets"][1]["zone"] = "zone-b"
        self.data["group"]["observed"] = 2
        report = summarize(self.data)
        self.assertEqual(report["healthy_zones"], ["zone-a", "zone-b"])
        self.assertEqual(report["capacity_shortfall"], 0)

    def test_unused_and_unhealthy_are_not_healthy(self):
        for target, state in zip(self.data["targets"], ("unused", "unhealthy")):
            target["state"] = state
        report = summarize(self.data)
        self.assertEqual(report["states"], {"unused": 1, "unhealthy": 1})
        self.assertEqual(report["healthy_zones"], [])

    def test_empty_registration(self):
        self.data["targets"] = []
        report = summarize(self.data)
        self.assertEqual(report["registered"], 0)
        self.assertEqual(report["states"], {})

    def test_duplicate_target_rejected(self):
        self.data["targets"].append(self.data["targets"][0])
        with self.assertRaisesRegex(ValueError, "duplicate"):
            summarize(self.data)

    def test_invalid_capacity_rejected(self):
        for value in (-1, True, "2"):
            with self.subTest(value=value):
                self.data["group"]["observed"] = value
                with self.assertRaises(ValueError):
                    summarize(self.data)

    def test_missing_zone_rejected(self):
        del self.data["targets"][0]["zone"]
        with self.assertRaises(KeyError):
            summarize(self.data)
