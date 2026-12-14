---
name: backend-engineering
description: Use when an API, service, worker or integration changes.
---

# Backend Engineering

## Activation

Use this skill when an API, service, worker or integration changes. Read project instructions and the current change first. Open `ARCHITECTURE.md` relative to the framework root, which is `.production-grade-ai/` in installed projects.

## Implementation standards

Define versioned request, response and error contracts. Authorize at the object boundary. Bound filters and pagination. Make repeated writes safe. Set timeouts, telemetry and shutdown semantics.

## Verification

Exercise valid, invalid, unauthorized, duplicate, cancelled and timed-out calls. Verify redacted structured logs and old-client behavior.

## Acceptance criteria

The contract, status codes, safe retries and readiness behavior are covered by executable tests.

Return relevant files, observable results and any unverified assumptions to the project report.
