# Validation

## 0.2.1 — release validation, 2027-01-01

- All 12 Python authoring tests passed, including byte-identical builds,
  version alignment, packaged documentation, floor messages and placeholders.
- `node --test tests/example.test.mjs` passed: the package exports `setup`, the
  example uses the public sheet API, authored names remain text, and the language
  listener is disposed when the section closes.
- All three catalogs contain 6,789 matching keys, 142 more than 0.2.0. The merge
  retains the published Spanish reviews and corrects the grammar of one existing
  Portuguese scene-loading error.
- The host's `scripts/audit_translations.py` reported zero catalog errors and
  zero missing explicit native translation calls against VTT 0.6.1 preparation.
- `tests/browser_catalogs.py` installed the candidate ZIP in an isolated host.
  All packaged translations matched the host adapter in English, Brazilian
  Portuguese and Spanish, with no page errors. Package management at 1280px and
  update progress at 390px passed; Portuguese desktop and Spanish mobile
  screenshots were inspected.
- The host's floor-spatial acceptance covered openings and stairs in English,
  Portuguese and Spanish before release preparation, including mobile layouts.
- Local ZIP SHA-256:
  `e162af368d6e9fa18b90bff37949a7fe1d47f659004dc9c3ae1b5811283093e9`.

Official publication uses the Marketplace workflow and its protected signing
step. The signed catalog and provenance identify the final archive and source
commit; the browser checks above validate the reviewed local candidate.

## 0.2.0 — release validation, 2026-12-28

- All 11 authoring tests passed, including byte-identical builds, matching
  versions, complete reviewed entries and placeholders.
- All three catalogs contain 6,647 matching keys, 201 more than 0.1.8. No existing
  translation changed.
- The host's `scripts/audit_translations.py` reported zero catalog errors and
  zero missing explicit translation calls against the VTT 0.5.0 development source.
- `tests/browser_catalogs.py` passed in English, Brazilian Portuguese and Spanish
  with the candidate ZIP on that source.
- The new regions, exploration, travel, encounters, merchant, chest and drop screens
  were opened in Brazilian Portuguese and Spanish, for the GM and a player, and showed
  no text of this release in English.
- Local ZIP SHA-256:
  `1ff592d1a27ddc711f30ac9a6874263f4d430163af1d5a5893a585173be6dfbf`.

## 0.1.8 — release validation, 2026-12-26

- All 11 authoring tests passed, including byte-identical builds, matching
  versions, complete reviewed entries and placeholders.
- All three catalogs contain 6,446 matching keys, 368 more than 0.1.7. The
  review changed 295 existing Spanish translations and seven others. Historical keys remain available.
- The host's `scripts/audit_translations.py` reported zero catalog errors and
  zero missing explicit translation calls against the final VTT 0.4.6 source.
- `tests/browser_catalogs.py` passed in English, Brazilian Portuguese and Spanish
  with the candidate ZIP on the final VTT 0.4.6 source, which ships only English.
- VTT 0.4.5 and earlier apply their own copy over this package, so the
  changed translations appear only once the host stops shipping that copy.
- Local ZIP SHA-256:
  `0e2c7d677301687589320f9ad99759e7cafff79f110285d738b18ade529bbf22`.

## 0.1.7 — release validation, 2026-12-20

- All authoring tests passed (`python -m unittest discover -s tests
  -p 'test_*.py'`, with the host checkout on `PYTHONPATH`), including deterministic
  builds, matching versions, complete reviewed entries, inventory coverage,
  placeholders and packaged documentation.
- All three catalogs contain 6,078 matching keys. All 4,940 Portuguese and 3,898
  Spanish host override pairs agree with the packaged catalogs. Historical keys
  remain available.
- The host's `scripts/audit_translations.py` reported zero catalog errors and
  zero missing explicit translation calls against Gravewright VTT 0.4.5.
- `tests/browser_catalogs.py` installed the release ZIP through the real host
  installer in a disposable database. English, Brazilian Portuguese and Spanish
  passed: every packaged translation matched the loaded host adapter, and the
  package manager and update window rendered in the selected language without
  uncaught page errors. The host's `token_route_localization.py` scenario passed
  with the same ZIP.

Browser reproduction requires `GRAVEWRIGHT_ROOT`, `TRANSLATOR_ZIP`, a configured
Playwright browser path and an unused installation-local `--output` directory.
Update statuses are synthetic and no application update is requested. Catalog
parity and audited calls do not establish exhaustive visual or linguistic coverage
of every screen. Extension-owned translations remain in their own packages.

## 0.1.5 — local release candidate validation, 2026-12-12

- All six authoring tests passed, including two byte-identical builds, matching
  versions, complete catalog keys, valid parameters and packaged documentation.
- All three catalogs contain 5,821 keys: 2,132 additions over 0.1.4. The reviewed
  host overrides and authoring overrides agree, including corrections to existing
  translations. Historical source keys remain available.
- The host translation audit returned no errors and no untranslated explicit
  calls against the prepared VTT 0.4.1 source. Three additional permission and
  assistant labels identified by that audit were translated in both languages.
- All six host JavaScript i18n and native-localization tests passed.
- Local ZIP SHA-256:
  `357c2501ab755a6aa0d073210d7e6fb05c272f1f0684cd67bddd0732de40cc4d`.

This validates the local candidate. It does not claim signing, publication or
installation of the final Marketplace artifact. Official signing uses the protected
Marketplace workflow and records its exact source commit and archive digest.
Translator supplies catalogs; the corresponding features require VTT 0.4.1.

## 0.1.4 — release candidate validation, 2026-10-25

- All four authoring tests passed, including byte-identical deterministic builds,
  matching project/application/manifest versions and packaged documentation links.
- All three catalogs contain 3,689 matching keys: 105 additions over 0.1.3.
  Every translation preserves the source's named and numbered parameters.
- The host translation audit returned no errors and no unmatched explicit calls.
  The final audit added the existing reviewed Portuguese and Spanish translations
  for the player rehearsal's Test actor label.
- All six host JavaScript i18n/localization tests passed for catalog isolation,
  cleanup, fallback, parameter validation and native startup localization.
- Local ZIP SHA-256:
  `1eecd263b8a18aea194fc3d454e998a0eccd046e2b614c01d495688981acc2fe`.
- The corresponding host's Smart Object shader-control Playwright checks passed
  in English, Brazilian Portuguese and Spanish before release preparation.

These checks cover the candidate source and local package. Official signing and
publication use the Marketplace workflow with the exact reviewed source commit;
the workflow's provenance and signed catalog identify the final public artifact.
The new host controls are provided by Gravewright VTT 0.3.3, not by this package.

## 0.1.4 — source validation, 2026-10-25

- All four authoring tests passed, including deterministic byte-identical builds,
  extraction checks and coverage of the new table controls and parameters.
- Python project, application and manifest versions match at `0.1.4`.
- Each language contains 3,626 entries: 42 additions over 0.1.3, with matching
  source keys and placeholders. The Portuguese cell caption's accent is corrected.
- The host's translation audit returned no errors and no unmatched explicit calls.
- Playwright installed these catalogs in an isolated host fixture and verified
  English, Brazilian Portuguese and Spanish across pointer preferences, keyboard
  shortcuts, measurement titles, empty maps, scene audiences and Smart Object areas.
- Authored names and titles stayed unchanged; disabling and re-enabling the
  language package preserved the account's locale choice and English fallback.
- The source inventory was regenerated from the corresponding host sources.

These checks cover source changes and local fixture packages. They do not claim
Marketplace signing or publication of a 0.1.4 release asset.

## 0.1.3 — local release validation, 2026-10-23

- All three authoring tests passed, including two byte-identical deterministic
  builds and extraction of direct and adapter translation calls.
- Python project, application and manifest versions match at `0.1.3`.
- Each catalog contains 3,584 entries with matching keys and placeholders.
- All 3,012 original key/value pairs in each 0.1.2 catalog remain unchanged.
- The host translation audit returned no errors and no unmatched native calls.
- The build test checked portable ZIP contents, documentation links and examples.

The candidate is built from the source prepared for 0.1.3. Local checks do not
claim Marketplace signing, publication or acceptance of the final signed package.
The visibility title and dynamic messages also require the corresponding host
code fixes; this catalog release does not update the VTT application.

## 0.1.2 — local release validation, 2026-10-11

- The Django build test passed: two builds produced identical bytes and SHA-256.
- Python project, application and manifest versions match at `0.1.2`.
- Each authoring catalog contains 3,012 entries; key and placeholder validation passed.
- The host translation audit returned no errors and no unmatched native translation calls.
- Five host JavaScript tests passed for isolation, lifecycle, locale fallback,
  placeholder validation, listeners and initial native locale configuration.
- Documentation, example assets and all relative Markdown links inside the ZIP
  were checked by the build test.
- The documented JavaScript example ran against the real host translation adapter
  in English, Portuguese and Spanish, including locale events and lifecycle cleanup.
- The broader pre-release translation review exercised English, Portuguese and
  Spanish with Playwright on isolated host data; this was a host/source review,
  not a Marketplace installation of the final 0.1.2 ZIP.

The local artifact is `dist/translator-0.1.2.zip`; its checksum is recorded in
`dist/SHA256SUMS.txt`. This validation does not claim signing, publication or online
acceptance of 0.1.2. The updated host API must be deployed with compatible modules.

## 0.1.0 — historical validation

The observations below describe the interface and release at that time. Current
language preferences are inside the table; see the current documentation.

Offline Chromium acceptance passed with the development Gravewright host and the final signed ZIP. The isolated package, database and media were removed when the test finished.

- Translator appears in Installed modules and has installation-wide activation.
- English, Brazilian Portuguese and Spanish can be selected only in internal account settings.
- Selected languages survive reloads and apply to campaigns, systems, installed modules, administration and the table shell.
- Translator is absent from per-table extension activation; no language selector appears on the table.
- Account/campaign names and protected chat content retain their original text.
- Deactivation removes the selector and restores English on reload.
- No JavaScript errors or unmapped controls were recorded on the visited pages.
- Django build validation checks complete catalog key sets, placeholders, archive contents and deterministic SHA-256 output.

The final catalog contains 2,607 entries per language. This is inventory coverage, not exhaustive screen coverage or a full linguistic review. User documents, PDFs and third-party interfaces are outside its scope. Longer machine-assisted translations may still need review.

Online Chromium acceptance also passed against the public catalog on marketplace `main` (commit `693da84`) and the GitHub v0.1.0 ZIP. The test began with an empty package database and no Translator Django authoring app. Installation used the actual Marketplace button, verified the signed record/archive, and repeated all three languages and deactivation checks. No unmapped controls were recorded on the visited pages.

Final ZIP SHA-256: `bd2f829639b5a75557b373cef48c408ebeb5e4565b6df03372eb27a7943caa29`.

Host regression validation: 279 Django tests, 62 JavaScript map model tests, and the signed-system marketplace Chromium test passed. The required host integration changes remain in the local Gravewright development checkout; they have not been published as part of the Translator repository.
