---
name: system-architecture
description: Use when a new boundary, dependency, contract or significant refactor.
---

# System Architecture

## Activation

Use this skill when a new boundary, dependency, contract or significant refactor. Read project instructions and the current change first. Open `ARCHITECTURE.md` relative to the framework root, which is `.production-grade-ai/` in installed projects.

## Implementation standards

Map entry points, trust boundaries, data ownership and call paths. Compare the smallest change with one alternative for cost, failure isolation and reversibility. Record an ADR for consequential choices.

## Verification

Walk the happy path, partial failure, retry and old-client path. Check cycles, deployment order and monitoring.

## Acceptance criteria

Boundaries have owners, compatibility is explicit and the design can be rolled back.

Return relevant files, observable results and any unverified assumptions to the project report.
