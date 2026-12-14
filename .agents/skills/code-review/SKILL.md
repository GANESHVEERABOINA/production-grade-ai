---
name: code-review
description: Use when a patch is proposed, a review is requested or a change is ready to deliver.
---

# Code Review

## Activation

Use this skill when a patch is proposed, a review is requested or a change is ready to deliver. Read project instructions and the current change first. Open `checklists/review.md` relative to the framework root, which is `.production-grade-ai/` in installed projects.

## Implementation standards

Read the diff and relevant callers. Trace requirements through error paths and data boundaries. Prioritize concrete correctness, privacy, accessibility and compatibility risks. Separate style suggestions.

## Verification

Reproduce each material concern with a minimal local case. Include file and line, impact, trigger, suggested fix and regression test. Review unrelated changes and lockfile churn.

## Acceptance criteria

Findings have severity and evidence. Remaining uncertainty and test gaps are explicit.

Return relevant files, observable results and any unverified assumptions to the project report.
