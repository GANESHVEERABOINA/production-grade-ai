# Evidence and release policy

An application release is blocked if any applicable mandatory check fails, lacks evidence or has uncertain scope. Every gate in [the catalog](quality-gates/gates.json) is mandatory for its stated scope. Use the [release checklist](checklists/readiness.md) and [report](templates/report.md). Review the actual results independently.

| Result | Meaning |
|---|---|
| PASS | The criterion was verified for this candidate and its evidence reviewed |
| FAIL | The observed behavior or measurement violated the criterion |
| NOT APPLICABLE | A conditional gate has an explicitly excluded scope and a documented factual reason |
| NOT VERIFIED | Evidence is missing, partial, stale, inaccessible, ambiguous or skipped |

A failed check stays failed even if its scope is subsequently changed. Rerun the fixed candidate and keep the original failure in its history. Do not reduce a gate, discard a failing test or update screenshots solely to obtain a pass.

## Verification matrix

| Layer | Required evidence when applicable |
|---|---|
| Static and package | Locked clean install, supported toolchain, lint, type checks, dependency and secret scans and optimized build. Check generated public output for sensitive data |
| Unit and component | Boundary values, state transitions, invalid input and disabled behavior. Verify accessible names, announcements and focus |
| Integration and API | Use disposable storage with actual constraints. Verify contracts, invalid requests, pagination, failures, transaction rollback, concurrent updates and idempotency. Identify service doubles explicitly |
| Identity and authority | Test valid login, expiry, recovery, logout, roles, ownership and tenant boundaries. Confirm denied requests have no side effects |
| End to end | Use isolated accounts and browser contexts for critical success and recovery paths. Include direct navigation, refresh, network failure and retry. Check console, page errors and unexpected requests |
| Responsive and visual | Agree on supported engines. Run Chromium, Firefox and WebKit where targeted. Check narrow, tablet, desktop, touch, zoom, large text and both themes. Stabilize fixtures, clock, fonts and motion. Review baselines and differences manually |
| Accessibility | Combine automated WCAG scans with screen reader, keyboard-only, contrast, target size, focus visibility, reflow, motion, error identification and accessible authentication checks. Record browser and assistive technology versions |
| Performance and reliability | Measure cold and warm journeys. Record trace, sizes, concurrency, dataset, percentile, saturation and error rate. Exercise timeouts, retry caps, partial dependency failure and recovery |
| Regression and operations | Reproduce defects before fixing where possible. Add a deterministic check and rerun affected suites. Rehearse deployment, monitoring, migration and rollback with redacted logs |

Use the project's existing tools. For a new Playwright suite, prefer role locators and web-first expectations, independent fixtures, loopback or authorized staging targets, no fixed sleeps, trace on failure and screenshots without private data. The optional [browser probe](templates/browser-check.mjs) only checks one local page. Extend it for the actual audience, roles and transitions.

## Starting performance budgets

[Machine-readable thresholds](quality-gates/budgets.json) use inclusive maxima. Set project-specific budgets with owners, rationale, sample size and measurement conditions before testing. Record exceptions as decisions and preserve previous baselines. No silent relaxation after a failure.

- Field p75 per route family and device class over a representative 28-day window targets LCP ≤ 2500 ms, INP ≤ 200 ms and CLS ≤ 0.1. Obtain consent where required, sample safely and avoid collecting user inputs or full private URLs. Low traffic or a local synthetic trace alone cannot prove a field percentile.
- For an initial public route start with gzip JS ≤ 170 KiB, gzip CSS ≤ 50 KiB and hero image ≤ 250 KiB. Count all critical resources including shared chunks. Measure request count, transfer, caching headers, long tasks and render work on a representative low-end device. Track image dimensions, unused code, font blocking, network waterfalls and cache invalidation.
- At agreed normal traffic, begin with service p95 ≤ 300 ms reads, ≤ 500 ms writes, query p95 ≤ 50 ms and server errors ≤ 0.1%. Specify payload, measurement boundary and cache hit rate. Use realistic sample distributions, compare cold and warm runs, and include timeouts in the denominator. For approved load tests specify ramp, steady interval, saturation limits and stop conditions. Never direct synthetic load at an unapproved environment.

## Evidence mechanics

Use [the CLI guide](quality-gates/README.md). Scope selection, factual interpretation and independent sign-off remain human responsibilities. The checker validates file hashes, scope and revision labels. It does not authenticate authors or inspect whether a screenshot proves a claim. Keep evidence private when sensitive. Review reports, access and provenance before promotion.
