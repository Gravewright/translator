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

    def test_host_texts_without_built_in_translations_are_covered(self):
        root = Path(__file__).resolve().parents[1]
        inventory = json.loads((root / 'source-inventory.json').read_text())
        for index, locale in enumerate(('pt-BR', 'es')):
            catalog = json.loads((root / f'gravewright_translator/catalogs/{locale}.json').read_text())
            for key in ('Install module', 'Not installed', 'Vision mode', 'Quick controls', 'Death marker',
                        'Release notes', 'Save privacy policy', 'Official references'):
                with self.subTest(locale=locale, key=key):
                    self.assertIn(key, inventory)
                    self.assertNotEqual(catalog[key], key)
            # One English word, two meanings: each has its own source text.
            for key, expected in {
                'Installed': ('Instalado', 'Instalado'), 'Installed packages': ('Instalados', 'Instalados'),
                'Classic': ('Clássica', 'Clásica'), 'Classic theme': ('Clássico', 'Clásico'),
                'NPC': ('NPC', 'PNJ'), 'Data controller': ('Controlador de dados', 'Responsable del tratamiento'),
            }.items():
                with self.subTest(locale=locale, key=key):
                    self.assertEqual(catalog[key], expected[index])

    def test_server_errors_people_can_cause_are_translated(self):
        root = Path(__file__).resolve().parents[1]
        for locale in ('pt-BR', 'es'):
            catalog = json.loads((root / f'gravewright_translator/catalogs/{locale}.json').read_text())
            for key in ('It is not your turn.', 'Only the GM can manage scenes.', 'Token is outside the map.',
                        'Unexpected token at position {position}', 'This journal already has 64 pages.',
                        'Use a name with 1 to {limit} characters.', 'Incompatible SDK'):
                with self.subTest(locale=locale, key=key):
                    self.assertNotEqual(catalog[key], key)
