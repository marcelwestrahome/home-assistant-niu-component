"""Unit tests keeping the translation files complete and in sync."""

from __future__ import annotations

import importlib
import json
import re
from pathlib import Path
import sys
import unittest

from tests.unit.ha_stubs import clear_niu_modules, install_homeassistant_stubs

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
TRANSLATIONS_DIR = REPOSITORY_ROOT / "custom_components" / "niu" / "translations"
REFERENCE_LANGUAGE = "en"


def key_paths(document, prefix: str = "") -> set[str]:
    """Return every leaf path of a nested translation document."""
    if not isinstance(document, dict):
        return {prefix}
    paths: set[str] = set()
    for key, value in document.items():
        paths |= key_paths(value, f"{prefix}.{key}" if prefix else key)
    return paths


class TranslationTest(unittest.TestCase):
    """Every shipped language must cover the same strings as English."""

    @classmethod
    def setUpClass(cls) -> None:
        sys.path.insert(0, str(REPOSITORY_ROOT))
        install_homeassistant_stubs()
        clear_niu_modules()
        cls.const = importlib.import_module("custom_components.niu.const")
        cls.camera_module = importlib.import_module("custom_components.niu.camera")
        cls.documents = {
            path.stem: json.loads(path.read_text(encoding="utf-8"))
            for path in sorted(TRANSLATIONS_DIR.glob("*.json"))
        }

    def test_reference_language_is_present(self) -> None:
        """English is the fallback Home Assistant uses for missing languages."""
        self.assertIn(REFERENCE_LANGUAGE, self.documents)
        self.assertGreater(len(self.documents), 1, "no translated language shipped")

    def test_languages_share_the_english_key_set(self) -> None:
        """A new string must be added to every language, or none of them."""
        expected = key_paths(self.documents[REFERENCE_LANGUAGE])
        for language, document in self.documents.items():
            with self.subTest(language=language):
                self.assertEqual(key_paths(document), expected)

    def test_every_sensor_has_a_translated_name(self) -> None:
        """Each sensor definition needs an entity name for every language."""
        expected = {
            config[0]
            for sensor, config in self.const.SENSOR_TYPES.items()
            if sensor != "LastTrackThumb"
        }
        for language, document in self.documents.items():
            with self.subTest(language=language):
                self.assertEqual(set(document["entity"]["sensor"]), expected)

    def test_camera_translation_key_matches_the_entity(self) -> None:
        """The camera's translation key must exist in the translation files."""
        translation_key = self.camera_module.LastTrackCamera._attr_translation_key
        for language, document in self.documents.items():
            with self.subTest(language=language):
                self.assertIn(translation_key, document["entity"]["camera"])

    def test_selector_covers_every_selectable_sensor(self) -> None:
        """The config-flow sensor list must be translated option by option."""
        expected = set(self.const.SENSOR_SLUGS)
        for language, document in self.documents.items():
            with self.subTest(language=language):
                options = document["selector"]["sensors"]["options"]
                self.assertEqual(set(options), expected)

    def test_every_key_is_a_slug(self) -> None:
        """hassfest rejects a translation key that is not lower-case snake case."""
        slug = re.compile(r"^[a-z0-9_]+$")
        sections = (
            ("entity", "sensor"),
            ("entity", "camera"),
            ("selector", "sensors", "options"),
        )
        for language, document in self.documents.items():
            for section in sections:
                node = document
                for part in section:
                    node = node[part]
                for key in node:
                    with self.subTest(language=language, key=key):
                        self.assertRegex(key, slug)

    def test_no_string_is_empty(self) -> None:
        """An empty string would render as a blank label in the interface."""
        for language, document in self.documents.items():
            for path in key_paths(document):
                value = document
                for part in path.split("."):
                    value = value[part]
                with self.subTest(language=language, string=path):
                    self.assertIsInstance(value, str)
                    self.assertTrue(value.strip())


if __name__ == "__main__":
    unittest.main()
