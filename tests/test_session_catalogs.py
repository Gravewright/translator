"""Recent table and administration messages survive authoring and packaging."""
import json
from pathlib import Path
import unittest


class SessionCatalogTests(unittest.TestCase):
    def test_recent_controls_are_translated_and_inventoried(self):
        root = Path(__file__).resolve().parents[1]
        inventory = json.loads((root / 'source-inventory.json').read_text())
        keys = (
            'VTT and package updates', 'Modules and systems', 'View modules',
            'View systems', 'Confirming update', 'Current step progress',
            'Check connection', 'Waiting for confirmation', 'Reload page',
            'Package updated from ZIP. The previous version was replaced.',
            'Table modules changed meanwhile. Review the list and try again.',
            'Ruleset: {name}', 'Table name', 'Local port (1-65535)',
        )
        for locale in ('pt-BR', 'es'):
            catalog = json.loads((root / f'gravewright_translator/catalogs/{locale}.json').read_text())
            for key in keys:
                with self.subTest(locale=locale, key=key):
                    self.assertIn(key, inventory)
                    self.assertTrue(catalog[key].strip())
                    self.assertNotEqual(catalog[key], key)
            # The presentation caption follows the selected interface language.
            self.assertEqual(catalog['Show Players'], 'Revelar' if locale == 'pt-BR' else 'Mostrar a los jugadores')
