---
name: ss14-virtual-items
description: "Virtual items, Unremoveable, and special containers. Critical for HandOffer and interaction safety."
type: knowledge
lifecycle: active
---

# Virtual Items & Special Containers

## Components

- VirtualItemComponent — cannot be transferred normally.
- UnremoveableComponent — cannot be dropped/removed.
- Borg module containers and installed modules.

## Single Source of Truth

Always centralize checks in one method (e.g. CanHandOff):
- Block virtual
- Block unremoveable
- Block module internals
- Then normal CanDrop

## Why It Matters

Multiple PRs fixed issues where virtual or module items could be given via Alt+LMB.
Tests must cover these cases explicitly.
