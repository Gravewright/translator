"""Reviewed 0.4.1 messages survive catalog rebuilds and retain parameters."""
import json
from pathlib import Path
import unittest


class BuilderCatalogTests(unittest.TestCase):
    def test_reviewed_values_are_present_in_both_catalogs(self):
        root = Path(__file__).resolve().parents[1]
        reviewed = json.loads((root / 'scripts/reviewed.json').read_text(encoding='utf-8'))
        for index, locale in enumerate(('pt-BR', 'es')):
            catalog = json.loads((root / f'gravewright_translator/catalogs/{locale}.json').read_text(encoding='utf-8'))
            for key, pair in reviewed.items():
                with self.subTest(locale=locale, key=key):
                    self.assertEqual(catalog[key], pair[index])

    def test_builder_features_have_translations(self):
        root = Path(__file__).resolve().parents[1] / 'gravewright_translator/catalogs'
        keys = (
            'Procedural maps', 'Custom background color', 'Advanced settings',
            'Show asset library', 'Map only (Tab)', 'Asset collection',
            'Initial size (cells)', 'Favorites', 'Recently used',
            'Small thumbnails', 'Add to favorites: {name}',
            'Use an asset default size between 0.05 and 100 cells.',
        )
        source = json.loads((root / 'en.json').read_text(encoding='utf-8'))
        for locale in ('pt-BR', 'es'):
            catalog = json.loads((root / f'{locale}.json').read_text(encoding='utf-8'))
            for key in keys:
                with self.subTest(locale=locale, key=key):
                    self.assertEqual(source[key], key)
                    self.assertTrue(catalog[key].strip())
                    self.assertNotEqual(catalog[key], key)
