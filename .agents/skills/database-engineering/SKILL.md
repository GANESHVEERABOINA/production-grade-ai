---
name: database-engineering
description: Use when a schema, query, migration, index or data lifecycle changes.
---

# Database Engineering

## Activation

Use this skill when a schema, query, migration, index or data lifecycle changes. Read project instructions and the current change first. Open `templates/migration.md` relative to the framework root, which is `.production-grade-ai/` in installed projects.

## Implementation standards

Model ownership, keys, uniqueness and constraints. Identify transaction boundaries and lock ordering. Plan expand, backfill, verify and contract steps with recovery points.

## Verification

Compare query plans at representative cardinality. Test concurrent writers, re-running a migration, failed batches and restoring a disposable backup.

## Acceptance criteria

Constraints survive races, old readers remain supported and the restore procedure meets defined recovery objectives.

Return relevant files, observable results and any unverified assumptions to the project report.
