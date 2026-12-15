---
name: ss14-databases-migrations
description: "Database access, migrations, and schema changes in SS14. Use sparingly; most content does not touch DB."
type: knowledge
lifecycle: active
---

# Databases & Migrations

## When to Use

- Rare for content changes.
- Prefer CVars, prototypes, or in-memory state.
- Migrations only for persistent player data (profiles, etc.).

## Rules

- Never break existing migrations.
- Test migration up/down.
- See ss14-databases-system and ss14-migrations-system in original fork for details.

## From Analysis

Most Fish Station PRs avoided DB changes and used prototypes/CVars instead.
