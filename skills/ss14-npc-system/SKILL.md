---
name: ss14-npc-system
description: "NPC AI systems: HTN, FishNpcBrain, combat doctrines. Use when working on hostile or friendly NPC behavior."
type: knowledge
lifecycle: active
---

# NPC System

## FishNpcBrain (from open PR)

- Modes: Hunt, EngageRanged, EngageMelee, Reload, Search, Flee.
- Doctrines: Assault (close in) and Defense (hold distance).
- Disables HTN while brain runs.
- Vision radius boosts on expeditions.

## Patterns

- Prefer data-driven AI packages in prototypes.
- Test with integration tests that spawn NPCs and check mode transitions after ticks.
- Keep combat logic server-side.

## Related

See ss14-npc-system-core in original fork.
