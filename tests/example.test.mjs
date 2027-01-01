import test from 'node:test';
import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';

const load = async path => import('data:text/javascript;base64,' + Buffer.from(await readFile(new URL(path, import.meta.url))).toString('base64'));

test('the package and example use setup and dispose sheet language listeners', async () => {
  const entry = (await load('../gravewright_translator/package/main.js')).default;
  assert.deepEqual(Object.keys(entry), ['setup']);
  assert.equal(entry.setup({}), undefined);
  const example = (await load('../gravewright_translator/package/docs/examples/main.js')).default;
  const messages = JSON.parse(await readFile(new URL('../gravewright_translator/package/docs/examples/messages.json', import.meta.url)));
  let catalogs, render, options, listener, removed = false;
  let locale = 'en';
  globalThis.document = { createElement: () => ({ textContent: '' }) };
  const api = {
    assets: { json: async path => { assert.equal(path, 'locales/messages.json'); return messages; } },
    i18n: { register: data => { catalogs = data; }, onChange: callback => { listener = callback; return () => { removed = true; }; } },
    t: (key, params = {}) => catalogs[locale][key].replace(/\{([^}]+)\}/g, (_, name) => params[name]),
    sheet: { addSection: (callback, supplied) => { render = callback; options = supplied; } },
  };
  await example.setup(api);
  assert.equal(options.title, messages.en['sheet.title']);
  const root = { setAttribute: (name, value) => assert.deepEqual([name, value], ['translate', 'no']), replaceChildren(...children) { this.children = children; } };
  const dispose = render(root, { actor: { name: '<Settings>' } });
  assert.equal(root.children[1].textContent, messages.en['sheet.greeting'].replace('{name}', '<Settings>'));
  locale = 'pt-BR'; listener();
  assert.equal(root.children[0].textContent, messages['pt-BR']['sheet.title']);
  assert.equal(root.children[1].textContent, messages['pt-BR']['sheet.greeting'].replace('{name}', '<Settings>'));
  dispose(); assert.equal(removed, true);
  delete globalThis.document;
});
