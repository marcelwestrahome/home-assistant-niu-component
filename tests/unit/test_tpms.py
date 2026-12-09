"""TPMS parser tests from anonymized real NIU response shapes."""
from __future__ import annotations

import importlib
import json
from datetime import datetime, timezone
from pathlib import Path
import sys
import unittest

from tests.unit.ha_stubs import clear_niu_modules, install_homeassistant_stubs

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]


class TpmsApiTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        sys.path.insert(0, str(REPOSITORY_ROOT))

    def setUp(self) -> None:
        install_homeassistant_stubs()
        clear_niu_modules()
        self.api_module = importlib.import_module("custom_components.niu.api")
        self.const = importlib.import_module("custom_components.niu.const")
        self.api = self.api_module.NiuApi("u", "p", 0)
        fixture = REPOSITORY_ROOT / "tests" / "fixtures" / "tpms_status_anonymized.json"
        self.api.dataTireGaugeStatus = json.loads(fixture.read_text(encoding="utf-8"))["payload"]

    def test_status_payload_exposes_bar_and_celsius_measurements(self) -> None:
        self.assertEqual(self.api.getDataTireGauge("front_pressure"), 2.06)
        self.assertEqual(self.api.getDataTireGauge("rear_pressure"), 2.45)
        self.assertEqual(self.api.getDataTireGauge("front_temperature"), 14)
        self.assertEqual(self.api.getDataTireGauge("rear_temperature"), 15)

    def test_timestamp_is_a_utc_datetime_not_a_freshness_assessment(self) -> None:
        self.assertEqual(
            self.api.getDataTireGauge("rear_timestamp"),
            datetime(2026, 11, 26, 18, 0, 9, tzinfo=timezone.utc),
        )

    def test_sensor_metadata_uses_native_units_and_device_classes(self) -> None:
        front_pressure = self.const.SENSOR_TYPES["TirePressureFront"]
        rear_timestamp = self.const.SENSOR_TYPES["TireLastUpdateRear"]
        self.assertEqual(front_pressure[1:5], ["bar", "front_pressure", self.const.SENSOR_TYPE_TPMS, "pressure"])
        self.assertEqual(rear_timestamp[1:5], ["", "rear_timestamp", self.const.SENSOR_TYPE_TPMS, "timestamp"])

    def test_vehicle_without_tpms_has_no_values(self) -> None:
        self.api.dataTireGaugeStatus = None
        self.assertIsNone(self.api.getDataTireGauge("front_pressure"))
        self.assertIsNone(self.api.getDataTireGauge("rear_timestamp"))

    def test_tpms_sensors_are_opt_in_by_default(self) -> None:
        self.assertTrue(all(not sensor.startswith("Tire") for sensor in self.const.DEFAULT_SENSORS))
        self.assertTrue(any(sensor.startswith("Tire") for sensor in self.const.AVAILABLE_SENSORS))

    def test_update_uses_status_endpoint_once(self) -> None:
        calls = []
        payload = {"status": 0, "data": {}}
        self.api.get_info = lambda path: calls.append(path) or payload
        self.api.updateTireGauge()
        self.assertEqual(calls, [self.const.TIRE_GAUGE_STATUS_API_URI])
        self.assertIs(self.api.dataTireGaugeStatus, payload)

    def test_optional_tpms_api_error_does_not_break_the_integration(self) -> None:
        """Vehicles without the accessory must retain their core NIU data."""
        self.api.get_info = lambda path: (_ for _ in ()).throw(
            self.api_module.NiuResponseError("TPMS accessory is not available", 40401)
        )

        self.api.updateTireGauge()

        self.assertIsNone(self.api.dataTireGaugeStatus)

    def test_missing_or_empty_tpms_measurement_is_none(self) -> None:
        self.api.dataTireGaugeStatus = {"data": {"front": {"data": []}}}
        self.assertIsNone(self.api.getDataTireGauge("front_pressure"))
        self.assertIsNone(self.api.getDataTireGauge("rear_temperature"))

    def test_unknown_units_are_not_mislabeled(self) -> None:
        front = self.api.dataTireGaugeStatus["data"]["front"]
        front["pressure_unit"] = "psi"
        front["temperature_unit"] = "f"
        self.assertIsNone(self.api.getDataTireGauge("front_pressure"))
        self.assertIsNone(self.api.getDataTireGauge("front_temperature"))

    def test_invalid_values_do_not_escape_parser(self) -> None:
        sample = self.api.dataTireGaugeStatus["data"]["front"]["data"][0]
        for invalid in (None, True, "bad", float("nan"), float("inf")):
            with self.subTest(value=invalid):
                sample["tire_pressure"] = invalid
                self.assertIsNone(self.api.getDataTireGauge("front_pressure"))
        for invalid in (0, -1, 10**30, "bad", True):
            with self.subTest(timestamp=invalid):
                sample["time_stamps"] = invalid
                self.assertIsNone(self.api.getDataTireGauge("front_timestamp"))


if __name__ == "__main__":
    unittest.main()
