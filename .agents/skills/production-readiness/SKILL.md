---
name: production-readiness
description: Use when a build is a release candidate or a readiness claim is requested.
---

# Production Readiness

## Activation

Use this skill when a build is a release candidate or a readiness claim is requested. Read project instructions and the current change first. Open `checklists/readiness.md` relative to the framework root, which is `.production-grade-ai/` in installed projects.

## Implementation standards

Freeze the candidate revision. Identify applicable scope and collect redacted evidence. Evaluate every mandatory gate. Record owners, rollout, alert thresholds and rollback conditions.

## Verification

Run the gate checker with the exact revision. Inspect artifacts and confirm independent review. A missing proof, stale result, unresolved failure or unexplained exclusion blocks release.

## Acceptance criteria

A decision report lists every gate and limitation. Only verified applicable passes permit recommending release.

Return relevant files, observable results and any unverified assumptions to the project report.
