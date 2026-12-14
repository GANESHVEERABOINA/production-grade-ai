---
name: frontend-engineering
description: Use when client code, routing, state, forms or rendering changes.
---

# Frontend Engineering

## Activation

Use this skill when client code, routing, state, forms or rendering changes. Read project instructions and the current change first. Open `ARCHITECTURE.md` relative to the framework root, which is `.production-grade-ai/` in installed projects.

## Implementation standards

Use the existing router and feature boundaries. Keep shareable filters in the URL. Separate remote data from transient controls. Validate feedback at the field, cancel stale requests and handle route failures.

## Verification

Run lint, types, component tests and production build. Exercise direct URLs, slow requests, empty results, retries, browser history and keyboard behavior in a browser.

## Acceptance criteria

States are deterministic, bundles fit budget and forms preserve safe edits after a failure.

Return relevant files, observable results and any unverified assumptions to the project report.
