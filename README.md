# Translator 0.2.1

Translator supplies language catalogs for Gravewright VTT.
English is the source language; version 0.2.1 contains 6,789 catalog
entries for Brazilian Portuguese and Spanish. Users choose their personal interface language
inside a table's **Settings → Preferences**. The choice is saved to their account;
switching language reloads the page while preserving the table URL.

Install the signed Translator package through the Gravewright Marketplace and
enable it in each table’s module settings. Installed catalogs also translate the
Inside pages. Reload open pages after activation
or deactivation. No external translation service, API key or model download is
required at runtime.

## Changes in 0.2.1

The catalogs add 142 entries per language for Gravewright VTT 0.6.1: floor maps,
alignment, openings, automatic stairs, token transfers, legacy-floor conversion
and their validation messages. They also cover the current module API status,
startup failures and module-data removal. Published 0.2.0 translations retain
their reviewed Spanish corrections; one Portuguese scene-loading message
receives a grammar correction.

The package entry and integration examples now use the browser's `setup(api)`
contract. The host still owns language selection, permissions and persistence;
Translator provides catalogs. Install this release through Marketplace and reload
open pages to load the new messages.

## Changes in 0.2.0

The catalogs add 201 entries per language for Gravewright VTT 0.5.0: hexagonal
grids, regions and points of interest, exploration, travel, encounters, automatic
terrain, maps inside maps, merchants, treasure chests and creature drops. They
include the errors people can cause in these tools; errors that only a malformed
request produces remain in English. No existing translation changed.

The new controls belong to VTT 0.5.0. This version also works with earlier hosts.

## Changes in 0.1.8

The catalogs add 368 entries per language. They cover the texts that Gravewright
VTT 0.4.5 and earlier translated by themselves: package installation, privacy,
themes, updates, scene lighting and token controls. The VTT now ships only
English, and every other language comes from packages such as this one.

They also cover the VTT 0.4.6 additions (death markers, the protection of unseen
tokens, tables whose result is for the GM, the list of what an update breaks) and 224 server errors that people can
cause, such as permissions, limits, conflicts and dice expressions. Errors that
only a malformed request produces remain in English.

The review corrected 295 Spanish translations that had the wrong meaning or lost
part of the sentence, starting with buttons, titles, filters and menus.

Words that need two translations now have two source texts, such as **Installed**
and **Installed packages**. Brazilian Portuguese uses **NPC**; Spanish keeps **PNJ**.
The extractor also reads text inside template expressions.

This version also works with earlier hosts, which keep their own copy of some texts.

## Changes in 0.1.7

Presentation buttons use **Show Players** in English, **Revelar** in Brazilian
Portuguese and **Mostrar a los jugadores** in Spanish. Combat terminology was
reviewed, and token route summaries, distance savings, units and route selection
are translated.

The catalogs consolidate the recent table permissions, document presentation,
system edition selection and module/system update notifications. They also fill
missing package-installation, update-progress and map-tool messages, and correct
Spanish fallbacks in installation diagnostics. All 6,078 entries have matching
keys and interpolation parameters in English, Brazilian Portuguese and Spanish.
Reviewed authoring entries retain these translations across rebuilds.

The updated host package manager and update-progress window now use the official
Translator adapter. Extension-owned translations remain inside their system or
module and use its i18n namespace. Authored documents, asset names and legal
notices are not translated. The new controls belong to Gravewright VTT 0.4.5; this
language package does not upgrade the host.

## Changes in 0.1.6

The catalogs contain 5,996 entries per language, including 175 additional
host source keys. They cover wall sampling, detection/refinement progress and
errors, architecture, explored-area memory, GM movement restrictions and recent
table controls. Reviewed overrides and the source inventory are synchronized so
catalog rebuilds preserve these translations. The new controls belong to Gravewright VTT 0.4.3; this language package does not
upgrade the host.

## Changes in 0.1.5

The catalogs synchronize the host's reviewed translations through Gravewright VTT
0.4.1: 2,132 new source keys per language, plus reviewed corrections to existing
entries. Coverage includes procedural maps and their contextual errors, room shapes,
object spray, asset packs and credits, collections and families, library favorites,
recent images, thumbnail previews, initial image sizes and collapsible editor panels.
Earlier host controls also receive the reviewed translations missing from 0.1.4.
Named and numbered parameters and historical source keys remain available.

The new controls require the corresponding host features in VTT 0.4.1. This package
does not install or upgrade the VTT. Install the complete native platform package
for the first transition from VTT 0.4.0 or earlier to 0.4.1; follow the host's backup
and migration instructions. Translator itself still installs through Marketplace.

## Changes in 0.1.4

The catalogs add 105 source keys per language for empty maps, selective scene
activation, measurement titles, circular Smart Object areas, shared mouse
pointers, configurable keyboard shortcuts, token appearance, Map Builder tools,
player rehearsal and Smart Object shader controls. Named and numbered parameters
remain unchanged, and the Portuguese cell caption has its accent restored.
The new controls require the corresponding host features in Gravewright VTT
0.3.3; installing the language package does not add those features to older hosts.

## Changes in 0.1.3

The catalogs contain 3,584 entries per language: 572 additions covering
native Translator calls, campaign preparation, Map Builder, clocks, clues, mind
maps, PDF fields and journal references. Existing catalog pairs remain unchanged;
new entries reuse reviewed host translations where available and preserve all
named and numbered parameters. The visibility-panel labels include full vision
and its mode descriptions. The original 3,012 translations from 0.1.2 are preserved.
The extractor now includes literal `t(...)` and `.t(...)` calls. See the
[changelog](gravewright_translator/package/docs/CHANGELOG.md) for compatibility details.

## Documentation / Documentação

The release ZIP includes the complete Portuguese documentation and integration
example assets:

- [Guia de instalação, compatibilidade e solução de problemas](gravewright_translator/package/docs/README.md)
- [Referência da API para módulos e sistemas](gravewright_translator/package/docs/API.md)
- [Desenvolvimento, build, testes e distribuição](gravewright_translator/package/docs/DEVELOPMENT.md)
- [Notas da versão](gravewright_translator/package/docs/CHANGELOG.md)
- [Exemplo JavaScript](gravewright_translator/package/docs/examples/main.js) e [catálogos JSON](gravewright_translator/package/docs/examples/messages.json)
- [Validation evidence](VALIDATION.md)
- [Generation tools and attribution](THIRD_PARTY_NOTICES.md)

## Compatibility

The package declares SDK `>=1.0.0 <2.0.0`. Catalogs require declarative language
packages, per-table activation and account language preferences. The current
browser API starts modules with `setup(api)` and exposes `api.i18n` and `api.t`.
**Installing Translator does not add or upgrade the host API.** The new native
controls require VTT 0.6.1; existing source messages remain available to older hosts.

The marketplace ZIP contains JSON catalogs, a manifest, a no-op JavaScript entry,
license and documentation. The Django app is for authoring/building; Python code
is never loaded from this marketplace package.

## Module integration

Register private catalogs in `setup(api)` and translate labels before giving
them to the public browser API:

```javascript
export default {
  setup(api) {
    api.i18n.register({
      en: { greeting: 'Welcome, {name}' },
      'pt-BR': { greeting: 'Boas-vindas, {name}' },
      es: { greeting: 'Bienvenido, {name}' },
    });
    api.sheet.addSection((root, { actor }) => {
      root.setAttribute('translate', 'no');
      const render = () => {
        root.textContent = api.t('greeting', { name: actor?.name || 'Arin' });
      };
      render();
      return api.i18n.onChange(render);
    });
  },
};
```

Catalogs are isolated by module ID. Lookup falls back from exact locale to base
language, English and finally the key. The API supports named/numbered parameters,
`has()`, `number()`, `onChange()` and automatic lifetime cleanup. English entries
are mandatory; other languages may be partial with matching placeholders.
Register again on every activation. `translate="no"` protects owned UI from the
legacy DOM translator; render plain text using `textContent`.

## Build and release

From the Gravewright checkout in PowerShell, with this repository at
`data/translator-source`:

```powershell
$env:PYTHONPATH = (Resolve-Path data/translator-source).Path
$env:DJANGO_SETTINGS_MODULE = 'gravewright_translator.dev_settings'
.venv/Scripts/python.exe -X utf8 manage.py build_translator --output data/translator-source/dist
```

The deterministic build emits the ZIP, `SHA256SUMS.txt` and `coverage.json`.
See the development guide for extraction, tests and signing. Official production
releases use the Marketplace's **Sign and publish package** workflow with an exact
source commit and the protected `release-signing` environment. A local build is
neither signed nor published.

## Coverage and license

Catalog coverage is inventory coverage, not a guarantee that every possible screen
is translated. Campaign/player names, chat, PDFs and authored documents remain
unchanged. Third-party modules translate their own UI through their private API
catalogs. Some uncommon machine-assisted strings may still need linguistic review.

MIT. See `gravewright_translator/LICENSE.txt` and `THIRD_PARTY_NOTICES.md`. Translation
models are not distributed or required at runtime.
