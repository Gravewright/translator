"""Table and scene controls keep reviewed messages in both languages."""
import json,re,unittest
from collections import Counter
from pathlib import Path

CATALOGS=Path(__file__).resolve().parents[1]/'gravewright_translator/catalogs'

FEATURE_KEYS = (
    'Entry settings', 'Condition style', 'On tokens (Classic)', 'Grouped (Gravewright)', 'Balanced', 'Performance',
    'Quality', 'Do not show again when entering this table',
    'Could not load entry settings. Please try again.', 'Could not save entry settings. Please try again.',
    'Roll for the campaign · /roll 2d6+1', 'Roll for the current scene · /rs 2d6+1',
    'Move a token you control within one cell of the door.',
    'Measurement title', 'Empty map', 'Activate after creation',
    'Activate for selected players', 'Select one or more players.',
    'Select one or more players. Other players stay on their current scene.',
    'Your current scene', 'Background color', 'Width (px)', 'Height (px)',
    'Choose a color, dimensions and whether to show the grid.', 'Create map',
    'Circular activation area', 'Activation radius (cells)',
    'Drag the circle handle to resize the area. Connect On area enter or On area exit in the Smart Object to run effects without clicking.',
    'Invalid activation radius.', 'Choose a Smart Object before setting its activation area.',
    'Mouse pointers', "Show participants' pointers", 'Share my pointer',
    "Choose whether to see other participants' pointers and share your own. Saved for your profile on this device.",
    'Shortcuts', 'Keyboard shortcuts',
    'Choose a field and press a key combination. Escape cancels recording. Saved for your profile on this device.',
    'Restore defaults', 'Unassigned', 'Unassign', 'Unassign shortcut for {action}',
    'Press a key combination…', 'Windows',
    'This combination is reserved for editing or the browser.',
    'This shortcut is already assigned to {action}.', ' / cell', 'Move {0}',
    'Invalid empty map settings.', 'Invalid grid visibility.', 'Invalid scene activation.',
    'Use positive whole numbers for map dimensions.', 'Select players from this campaign.',
    'A selected player cannot access this scene.',
)


class TableMessageTests(unittest.TestCase):
    def test_messages_are_translated_and_keep_their_parameters(self):
        parameters=re.compile(r'\{(?:[A-Za-z_][A-Za-z0-9_.]*|\d+)\}')
        for locale in ('pt-BR','es'):
            messages=json.loads((CATALOGS/f'{locale}.json').read_text(encoding='utf-8'))
            for key in FEATURE_KEYS:
                with self.subTest(locale=locale,source=key):
                    self.assertTrue(messages[key].strip())
                    self.assertNotEqual(messages[key],key)
                    self.assertNotRegex(messages[key],r'\w\?\w','Replacement characters inside a word.')
                    self.assertEqual(Counter(parameters.findall(key)),Counter(parameters.findall(messages[key])))


if __name__=='__main__':
    unittest.main()
