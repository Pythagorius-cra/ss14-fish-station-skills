---
name: ss14-loadouts-system
description: "Loadouts, role equipment, starting gear in SS14. Use when adding or modifying character loadouts."
type: knowledge
lifecycle: active
---

# Loadouts System

## Structure

- YAML prototypes for loadouts.
- RoleLoadoutComponent or similar.
- Often combined with species/IPC specific gear.

## From PRs

- IPC modules, tool modules, syndicate batteries were added via loadouts + prototypes.
- Extra module slots required both code and YAML changes.
- Always update localization for new items.

## Rules

- Prefer data-driven loadouts over hardcode.
- Test by spawning role and checking inventory.
