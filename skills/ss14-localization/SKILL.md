---
name: ss14-localization
description: "Localization with Fluent (.ftl) in SS14. Use when adding or updating player-facing text."
type: workflow
lifecycle: active
---

# Localization

## Files

- Resources/Locale/en-US/ and ru-RU/ (or project-specific).
- Keys must match prototype name/description fields.

## Rules

- All new strings go into .ftl.
- CI checks Prototype ↔ FTL parity.
- Prefer English keys, provide both en and ru if the fork supports it.

## Example

```ftl
fish-ipc-module-name = IPC Module
fish-ipc-module-desc = Extra module slot for IPCs.
```

From many PRs: every tweak to IPC, announcements, UI required .ftl updates.
