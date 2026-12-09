"""Regression checks for the anonymized TPMS API captures."""
import json
from pathlib import Path
import unittest


FIXTURES = Path(__file__).parents[1] / "fixtures"
SENSITIVE_KEYS = {
    "id", "deviceid", "sn", "serial", "mac", "imei", "token", "auth",
    "password", "latitude", "longitude", "lat", "lng", "location", "address",
}


def assert_anonymized(testcase, value):
    if isinstance(value, dict):
        for key, item in value.items():
            if key.lower() in SENSITIVE_KEYS:
                testcase.assertEqual(item, "[REDACTED]", key)
            assert_anonymized(testcase, item)
    elif isinstance(value, list):
        for item in value:
            assert_anonymized(testcase, item)


class TpmsFixtureTest(unittest.TestCase):
    def test_captured_fixtures_are_json_and_anonymized(self):
        files = sorted(FIXTURES.glob("tpms_*_anonymized.json"))
        self.assertEqual(len(files), 2)
        for fixture in files:
            with self.subTest(fixture=fixture.name):
                assert_anonymized(self, json.loads(fixture.read_text(encoding="utf-8")))
