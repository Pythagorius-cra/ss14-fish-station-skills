---
name: ss14-gravity
description: "SharedGravitySystem and weightless do-after movement. Use when gravity generators or weightless break conditions change."
type: knowledge
lifecycle: active
---

# Gravity and weightlessness

Weightlessness is shared. Do-afters that set `BreakOnWeightlessMove` care about this system. Cuff self-breakout sets `BreakOnWeightlessMove = false` so floating does not cancel the bar by itself. Grid gravity uses `GravityComponent`; entities that can float carry `GravityAffectedComponent`.

## Timeless rules

1. Use `IsWeightless` / `RefreshWeightless` instead of reading grid `GravityComponent` by hand from gameplay code.
2. Call `RefreshWeightless` after parent, body type, clothing override, or grid gravity changes.
3. `IsWeightlessEvent` subscribers can force weightless — honor `Handled`.
4. Do not “fix” floating cancel of cuff breakout by editing gravity; fix do-after args (`ss14-doafter-system`).
5. Prefer `PopupEntity` for player-facing weightless feedback.

## How to re-verify

| Piece | Path / search |
| --- | --- |
| Weightless queries | `Content.Shared/Gravity/SharedGravitySystem.cs` |
| Shake partial | `Content.Shared/Gravity/SharedGravitySystem.Shake.cs` |
| Grid/map gravity flag | `Content.Shared/Gravity/GravityComponent.cs` |
| Per-entity state | `Content.Shared/Gravity/GravityAffectedComponent.cs` |
| Generator | `GravityGeneratorComponent.cs`, `SharedGravityGeneratorSystem.cs`, server `GravityGeneratorSystem.cs` |
| Clothing override | `Content.Shared/Clothing/EntitySystems/AntiGravityClothingSystem.cs` |
| Movement ignore | `Content.Shared/Movement/Systems/MovementIgnoreGravitySystem.cs` |
| Fish cuff args | `rg BreakOnWeightlessMove Content.Shared` (Fish cuff partial) |
| Alert id | `WeightlessAlert` constant on `SharedGravitySystem` |

## Source of truth

| Path | Role |
| --- | --- |
| `SharedGravitySystem.cs` | `IsWeightless`, `RefreshWeightless`, grid/map helpers |
| `GravityAffectedComponent` | Per-entity weightless state |
| `GravityComponent` | Grid/map gravity flag |
| Generator systems | Station gravity machines |
| `AntiGravityClothingSystem` | Clothing override → refresh |
| Fish cuff do-after args | `BreakOnWeightlessMove = false` |

## Public API (shape — re-read signatures)

```csharp
public bool IsWeightless(Entity<GravityAffectedComponent?> entity)
public bool IsWeightlessStatusFromGrid(Entity<GravityAffectedComponent?> entity)
public void RefreshWeightless(Entity<GravityAffectedComponent?> entity)
public void RefreshWeightless(Entity<GravityAffectedComponent?> entity, bool weightless)
public bool EntityOnGravitySupportingGridOrMap(Entity<TransformComponent?> entity)
public bool EntityGridOrMapHaveGravity(Entity<TransformComponent?> entity)
```

Events: `IsWeightlessEvent`, `WeightlessnessChangedEvent`, `GravityChangedEvent`.

## Procedures

1. **Query** — `IsWeightless` / `IsWeightlessStatusFromGrid`; do not read grid comps ad hoc from gameplay.
2. **Mutate** — after reparent / clothing / generator change, call `RefreshWeightless`.
3. **Subscribe** — tools that care about zero-g listen for `WeightlessnessChangedEvent`.
4. **Cuff breakout** — keep `BreakOnWeightlessMove = false` on Fish self-breakout args; do not “fix” floating cancel via gravity (`ss14-doafter-system`).
5. **Alerts** — use `WeightlessAlert` constant; re-read before documenting alert ids.

## MUST

1. Query/mutate weightless status through the shared gravity APIs.
2. Refresh after overrides and reparenting.
3. Listen for `WeightlessnessChangedEvent` when a tool must react to zero-g.

## MUST NOT

1. Treat weightlessness as a client-only visual.
2. Cancel cuff breakout solely because `BreakOnWeightlessMove` defaults true — Fish cuff args set it false (re-verify).
3. Invent a `StartWeightless` API; refresh is the public mutation path.

## Related skills

- `ss14-doafter-system` — `BreakOnWeightlessMove`, cuff breakout id
- `ss14-physics-system` — body types, shoves, throwing impulses
- `ss14-shuttles` — FTL / grid gravity while flying
- `ss14-clothing` — `AntiGravityClothingSystem`
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent gravity APIs

## Antipatterns

- Skipping `RefreshWeightless` after reparenting onto a shuttle without gravity.
- Assuming every grid has generators online.
