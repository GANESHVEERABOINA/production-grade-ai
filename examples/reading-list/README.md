# Example integration

This example uses a small static client, no account or API and no build dependencies. From a clean checkout of the framework, create a disposable sibling project.

```sh
mkdir -p ../reading-list/templates ../reading-list/design-system
cp templates/page.html ../reading-list/templates/
cp design-system/tokens.css ../reading-list/design-system/
python3 scripts/pga.py inspect ../reading-list
python3 scripts/pga.py init ../reading-list
python3 scripts/pga.py init ../reading-list --apply
python3 scripts/pga.py init ../reading-list
python3 -m http.server 8099 --bind 127.0.0.1 --directory ../reading-list
```

The last initialization should return no changes. Open http://127.0.0.1:8099/templates/page.html and verify that changing Topic updates the result count. Stop the local server when done. Only serve this disposable example directory without confidential files.

With a reviewed Playwright installation resolvable from this framework, run the following from a second terminal. Use a trusted local axe-core file through AXE_PATH for the optional accessibility scan. For an existing compatible engine, set CHROMIUM_PATH, FIREFOX_PATH or WEBKIT_PATH to its trusted Playwright-compatible executable.

```sh
node templates/browser-check.mjs http://127.0.0.1:8099/templates/page.html
```

The template checks the initial state, keyboard skip link, filtering, status message and dark mode at five widths. Repeat with ENGINE=firefox and ENGINE=webkit when available. Compare screenshots in .local-reports/browser manually. Replace the example journey before using this adapter on another project.

An agent opening the client reads the root AGENTS.md, then the installed master and applicable skills. A task like “Add a third reading topic” should trigger planning, design and frontend review, a changed filter expectation, browser verification, a focused diff and an evidence report. There is no justification for creating an API, login or deployment pipeline for this example.
