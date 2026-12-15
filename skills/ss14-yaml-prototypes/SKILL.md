---
name: ss14-yaml-prototypes
description: "Authoring YAML prototypes, localization (.ftl), and keeping them in parity. Use when adding entities, components, or strings."
type: workflow
lifecycle: active
---

# YAML Prototypes & Localization

## Rules from CI

- Changes to `.yml` trigger YAML/FTL rules and Prototype ↔ FTL parity checks.
- New prototypes must have matching localization keys.
- Prefer `_Fish/` folder for fork prototypes.

## Prototype Structure

```yaml
- type: entity
  id: FishMyEntity
  name: fish-my-entity-name
  description: fish-my-entity-desc
  components:
  - type: Sprite
    sprite: /Textures/_Fish/MyEntity.rsi
  - type: Item
```

## Localization (.ftl)

```ftl
fish-my-entity-name = My Entity
fish-my-entity-desc = A detailed description.
```

## Checklist

- [ ] Prototype ID unique
- [ ] All user-facing strings in .ftl
- [ ] YAMLLinter passes
- [ ] No missing keys (parity check)

From past PRs: IPC modules, loadouts, announcements, casings all required both YAML and FTL updates.
