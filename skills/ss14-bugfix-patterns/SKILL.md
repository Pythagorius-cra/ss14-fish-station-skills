---
name: ss14-bugfix-patterns
description: "Common bugfix patterns extracted from Fish Station PRs: hand offers, casings, handcuffs, IPC modules, virtual items, borg content. Use when fixing interaction or component bugs."
type: knowledge
lifecycle: active
---

# Bugfix Patterns from Real Fish Station PRs

## Hand Offer / Item Transfer (#687)

Problem: Alt+LMB could give VirtualItem, Unremoveable, or borg module contents.

Solution: single `CanHandOff` check called from CanOffer, CanTake, DoTake:
- Block `VirtualItemComponent`
- Block `UnremoveableComponent`
- Block borg module containers / installed modules / module hands
- Then fall back to normal `CanDrop`

Test: `HandOfferTest` covers virtual, borg, and normal item.

## Spent Casings (#686)

Problem: casings stayed forever.

Solution: `SpentCasingSystem` in `_Fish`:
- On Spent: remember time, block pickup
- Attach `TimedDespawn` when ejected
- CVar `fish.casing_despawn_seconds` (default 60)
- Caseless ammo with `deleteOnSpawn` removed immediately

## Handcuff Escape (#654)

- Successful push (`DisarmedEvent.Handled`) cancels self-breakout DoAfter and resets progress.
- Default BreakoutTime raised 15s → 60s (YAML overrides for makeshift stay).

## IPC / Borg Modules (#694)

- Extra module slot (4 instead of 3)
- Multitool replaced by omnitool in tool module
- Later PRs added EmpScreen, sealed Syndicate battery for combat roles, role-specific modules.

## General Rules

- Prefer one new system or partial in `_Fish` over editing many prototypes.
- Always add integration test.
- Check prediction safety if the change runs on client.
- Use CVars for tunable times/numbers.
- Block actions that should not be possible (virtual, unremoveable, module internals).

## When to Create New Component vs Extend

- New behavior that must be opt-in → new component.
- Fix existing interaction → extend existing system with early Can-check.
