# Framework verification

Verified on 14 December 2026 against [source revision 0942576](https://github.com/GANESHVEERABOINA/production-grade-ai/commit/0942576a52ded7a63358a0dd8f00a90872a7c2fd). This report and its captures were committed afterwards. The scope is the reusable framework, installer and example. No customer application is certified by these results.

## Execution record

| Check | Result | Observation |
|---|---|---|
| Framework suite | PASS | 23 tests on Python 3.12.14. [Runner record](examples/reading-list/framework-tests.json) and [GitHub Actions](https://github.com/GANESHVEERABOINA/production-grade-ai/actions/runs/49206883822) |
| Distribution | PASS | All 13 skill files have matching discovery metadata and required sections. The catalog contains 23 distinct gates. Local Markdown links and token contrast checks pass |
| Clean installation | PASS | Preview, apply and repeat on a separate static project. Repeat returned zero changes. The original HTML and CSS remained byte-for-byte unchanged |
| Installer safety | PASS | Tests cover existing guidance, edited managed files, conflicts, malformed managed blocks, symlinks and non-executing manifest inspection |
| Technology inspection | PASS | The read-only scan of a separate three-app checkout identified both React/Vite clients, the Express/Mongoose API, package locks and known script names. The framework was not installed there |
| Release evaluator | PASS | The real tests artifact passed its matching gate. Omitting the other 22 results blocked release with exit 1. Synthetic unit tests cover a complete report, mismatched gates, changed proofs, duplicate keys, stale revisions and exclusions |
| Explicit check runner | PASS | Verified success, nonzero exit, modified checkout and destination checks. Unreviewed command records require a reviewer note |
| Static checks | PASS | Python compilation, tabnanny, Node syntax for the browser adapter, tracked-file signature scan and Git whitespace checks succeeded |
| Example browser journey | PASS | Chromium 156, Firefox 162 and WebKit 27.2 at five widths each. Keyboard skip link, topic filtering, live count, theme switching, page width, HTTP and runtime checks passed |
| Automated accessibility | PASS | No axe-core 4.14.1 violations in 30 captured states for the WCAG A and AA tags selected in the [browser adapter](templates/browser-check.mjs) |
| Reference review | PASS | [15 read-only repository reviews](docs/references.md) with source links, license notes, activity and applicability |
| Production integrations | NOT APPLICABLE | The example has no authentication, database, payment, service deployment or production credentials |
| Manual accessibility and platform support | NOT VERIFIED | Full screen reader and device matrix, Windows, macOS and agent-specific auto-discovery require separate verification |
| Field performance and assurance | NOT VERIFIED | No field traffic, load test, comprehensive security audit, revision signing or independent release sign-off was available |

## Reproduce

Run the commands in [the installation guide](README.md) and [example instructions](examples/reading-list/README.md). Browser checks used Node 24.22.3 and Playwright 1.66.0 on Linux. WebKit needed additional Debian runtime libraries, supplied only in the test workspace. CI runs the Python suite and static checks. Browser captures here came from separate local runs. The signature scanner is a narrow check and has no access to secret histories or service configurations.

## Browser evidence

All captures are actual Playwright screenshots of the local example. Viewports were 900 CSS pixels tall. Each pair shows the initial light state and the filtered dark state.

| Engine | Width | Initial | After interaction |
|---|---|---|---|
| Chromium | 320 | [Initial](examples/reading-list/screenshots/chromium-320-initial.png) | [Filtered, dark](examples/reading-list/screenshots/chromium-320-filtered-dark.png) |
| Chromium | 390 | [Initial](examples/reading-list/screenshots/chromium-390-initial.png) | [Filtered, dark](examples/reading-list/screenshots/chromium-390-filtered-dark.png) |
| Chromium | 768 | [Initial](examples/reading-list/screenshots/chromium-768-initial.png) | [Filtered, dark](examples/reading-list/screenshots/chromium-768-filtered-dark.png) |
| Chromium | 1024 | [Initial](examples/reading-list/screenshots/chromium-1024-initial.png) | [Filtered, dark](examples/reading-list/screenshots/chromium-1024-filtered-dark.png) |
| Chromium | 1440 | [Initial](examples/reading-list/screenshots/chromium-1440-initial.png) | [Filtered, dark](examples/reading-list/screenshots/chromium-1440-filtered-dark.png) |
| Firefox | 320 | [Initial](examples/reading-list/screenshots/firefox-320-initial.png) | [Filtered, dark](examples/reading-list/screenshots/firefox-320-filtered-dark.png) |
| Firefox | 390 | [Initial](examples/reading-list/screenshots/firefox-390-initial.png) | [Filtered, dark](examples/reading-list/screenshots/firefox-390-filtered-dark.png) |
| Firefox | 768 | [Initial](examples/reading-list/screenshots/firefox-768-initial.png) | [Filtered, dark](examples/reading-list/screenshots/firefox-768-filtered-dark.png) |
| Firefox | 1024 | [Initial](examples/reading-list/screenshots/firefox-1024-initial.png) | [Filtered, dark](examples/reading-list/screenshots/firefox-1024-filtered-dark.png) |
| Firefox | 1440 | [Initial](examples/reading-list/screenshots/firefox-1440-initial.png) | [Filtered, dark](examples/reading-list/screenshots/firefox-1440-filtered-dark.png) |
| WebKit | 320 | [Initial](examples/reading-list/screenshots/webkit-320-initial.png) | [Filtered, dark](examples/reading-list/screenshots/webkit-320-filtered-dark.png) |
| WebKit | 390 | [Initial](examples/reading-list/screenshots/webkit-390-initial.png) | [Filtered, dark](examples/reading-list/screenshots/webkit-390-filtered-dark.png) |
| WebKit | 768 | [Initial](examples/reading-list/screenshots/webkit-768-initial.png) | [Filtered, dark](examples/reading-list/screenshots/webkit-768-filtered-dark.png) |
| WebKit | 1024 | [Initial](examples/reading-list/screenshots/webkit-1024-initial.png) | [Filtered, dark](examples/reading-list/screenshots/webkit-1024-filtered-dark.png) |
| WebKit | 1440 | [Initial](examples/reading-list/screenshots/webkit-1440-initial.png) | [Filtered, dark](examples/reading-list/screenshots/webkit-1440-filtered-dark.png) |

## Decision

The local framework and example checks above passed. A production release decision for any future application remains **NOT VERIFIED** until its owner supplies actual project scope and evidence, resolves failures and obtains review. No business logic or infrastructure from a client application is part of this installation.
