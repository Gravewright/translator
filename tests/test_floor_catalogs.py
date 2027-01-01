"""Floor operations retain reviewed strings, server failures and interpolation."""
import json
from pathlib import Path
import unittest


class FloorCatalogTests(unittest.TestCase):
    def test_floor_operations_are_reviewed_and_inventoried(self):
        root = Path(__file__).resolve().parents[1]
        inventory = json.loads((root / 'source-inventory.json').read_text())
        reviewed = json.loads((root / 'scripts/reviewed.json').read_text())
        keys = (
            'Floor openings', 'Create floor surface', 'Remove opening',
            'Stairs', 'Create stairs', 'Remove stair connection',
            'Move the controlling player to the destination',
            'The stairs destination is unavailable.', 'Invalid floor transition.',
            'Convert existing levels to maps', 'Transfer tokens here',
            'Alignment X (base map px)', 'Could not start.',
            'Requires module API {range}.', 'The {count} records of {table} are deleted.',
        )
        for index, locale in enumerate(('pt-BR', 'es')):
            catalog = json.loads((root / f'gravewright_translator/catalogs/{locale}.json').read_text())
            for key in keys:
                with self.subTest(locale=locale, key=key):
                    self.assertIn(key, inventory)
                    self.assertEqual(catalog[key], reviewed[key][index])
                    self.assertNotEqual(catalog[key], key)
