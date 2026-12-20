"""Install the local ZIP in an isolated host and exercise its real UI adapter.

Set GRAVEWRIGHT_ROOT and TRANSLATOR_ZIP, then pass --output with a fresh directory.
All update statuses are synthetic; no application update is requested.
"""
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
from zipfile import ZipFile

from playwright.sync_api import expect, sync_playwright

ROOT = Path(os.environ['GRAVEWRIGHT_ROOT']).resolve()
ARCHIVE = Path(os.environ['TRANSLATOR_ZIP']).resolve()
spec = importlib.util.spec_from_file_location('translator_host_fixture', ROOT / 'tests/e2e/map_builder.py')
harness = importlib.util.module_from_spec(spec)
spec.loader.exec_module(harness)


def shell(source, *args):
    subprocess.run([sys.executable, '-c', 'import django; django.setup();\n' + source, *args],
                   cwd=ROOT, env=os.environ.copy(), check=True)


def check_browser(base, seed, output, executable, db_snapshot):
    shell('from pathlib import Path\nimport sys\nfrom gravewright.modules.packages import host\n'
          "host().install_local(Path(sys.argv[1]).read_bytes(), expected_type='module')", str(ARCHIVE))
    with ZipFile(ARCHIVE) as archive:
        catalogs = {locale: json.loads(archive.read(f'locales/{locale}.json')) for locale in ('pt-BR', 'es')}
        version = json.loads(archive.read('manifest.json'))['version']
    cases, errors = [], []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(**({'executable_path': str(executable)} if executable else {}))
        context = browser.new_context(viewport={'width': 1280, 'height': 900}, reduced_motion='reduce')
        context.add_cookies([{**seed['sessions']['gm'], 'url': base}])
        page = context.new_page()
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.route('**/api/admin/updates/notification', lambda route: route.fulfill(json={
            'status': 'current', 'available': False, 'currentVersion': '0.4.3',
            'packages': {'status': 'current', 'updates': []},
        }))
        for locale in ('en', 'pt-BR', 'es'):
            shell('import sys\nfrom gravewright.accounts.models import User, UserPreference\n'
                  "UserPreference.objects.update_or_create(user=User.objects.get(role='owner'), defaults={'locale':sys.argv[1]})", locale)
            page.goto(base + '/inside?section=addons')
            expect(page.locator('html')).to_have_attribute('lang', locale)
            page.wait_for_function('!!window.gravewrightTranslator')
            expected = catalogs.get(locale, {})
            mismatches = page.evaluate('expected => Object.entries(expected).filter(([key, value]) => window.gravewrightTranslator.t(key) !== value).map(([key]) => key)', expected)
            assert not mismatches, (locale, mismatches[:10])
            expect(page.locator('[data-package-manager]')).to_be_visible()
            assert 'Translator' in page.locator('[data-package-manager]').inner_text()
            assert page.evaluate("window.gravewrightTranslator.t('Show Players')") == expected.get('Show Players', 'Show Players')
            if locale == 'en':
                assert page.evaluate("window.gravewrightTranslator.t('Waiting for confirmation')") == 'Waiting for confirmation'
            page.screenshot(path=str(output / f'packages-{locale}.png'), animations='disabled')
            # Exercise the actual shared window and translation adapter using
            # synthetic progress; never call an update endpoint.
            page.evaluate("""async () => {
                const {createUpdateProgress} = await import('/static/gravewright_web/inside/update-progress.js');
                const root = document.createElement('section'); document.body.append(root);
                window.reviewProgress = createUpdateProgress(root, {requestStatus: async () => ({
                    currentVersion: '1.0.0', automatic: {stage: 'download', busy: true, version: '1.0.1'}
                }), onStatus() {}});
                window.reviewProgressRoot = root;
                window.reviewProgress.start('1.0.1');
            }""")
            modal = page.locator('[data-update-progress]')
            expect(modal).to_be_visible()
            expect(modal.locator('[data-update-stage]')).to_have_text(expected.get('Confirming update', 'Confirming update'))
            expect(modal.locator('[data-update-progress-bar]')).to_have_attribute('aria-label', expected.get('Current step progress', 'Current step progress'))
            page.set_viewport_size({'width': 390, 'height': 844})
            page.screenshot(path=str(output / f'progress-{locale}.png'), animations='disabled')
            box = modal.bounding_box()
            assert box and box['x'] >= 0 and box['x'] + box['width'] <= 391, box
            page.evaluate("window.reviewProgress.failStart('');")
            expect(modal.locator('[data-update-stage]')).to_have_text(expected.get('Update could not be completed', 'Update could not be completed'))
            expect(modal.locator('[data-update-close]')).to_have_text(expected.get('Close', 'Close'))
            page.evaluate('window.reviewProgress.dispose(); window.reviewProgressRoot.remove();')
            page.set_viewport_size({'width': 1280, 'height': 900})
            cases.append(f'{locale}: installed ZIP catalog, package manager, update window and 390px viewport')
        assert not errors, errors
        context.close(); browser.close()
    return {'cases': cases, 'version': version, 'catalogEntries': {k: len(v) for k, v in catalogs.items()}, 'pageErrors': errors}


if __name__ == '__main__':
    harness.check_browser = check_browser
    harness.main()
