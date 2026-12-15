---
name: ss14-gravity
description: "SharedGravitySystem and weightless do-after movement. Use when gravity generators or weightless break conditions change."
type: knowledge
lifecycle: active
---

# Gravity and weightlessness

Weightlessness is shared. Do-afters that set `BreakOnWeightlessMove` care about this system. Cuff self-breakout sets `BreakOnWeightlessMove = false` so floating does not cancel the bar by itself. Grid gravity uses `GravityComponent`; entities that can float carry `GravityAffectedComponent`.

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Gravity/SharedGravitySystem.cs` | Weightless queries, refresh, grid/map checks |
| `Content.Shared/Gravity/SharedGravitySystem.Shake.cs` | Gravity shake update (called from `Update`) |
| `Content.Shared/Gravity/GravityComponent.cs` | Grid/map gravity enabled flag |
| `Content.Shared/Gravity/GravityAffectedComponent.cs` | Per-entity weightless state |
| `Content.Shared/Gravity/GravityGeneratorComponent.cs` | Generator shared data |
| `Content.Shared/Gravity/SharedGravityGeneratorSystem.cs` | Generator shared logic |
| `Content.Server/Gravity/GravitySystem.cs` | Server gravity |
| `Content.Server/Gravity/GravityGeneratorSystem.cs` | Server generator |
| `Content.Shared/Clothing/EntitySystems/AntiGravityClothingSystem.cs` | Clothing override via `IsWeightlessEvent` |
| `Content.Shared/Movement/Systems/MovementIgnoreGravitySystem.cs` | Movement ignore-gravity |

## Public API

From `SharedGravitySystem`:

```csharp
public bool IsWeightless(Entity<GravityAffectedComponent?> entity)
public bool IsWeightlessStatusFromGrid(Entity<GravityAffectedComponent?> entity)
public void RefreshWeightless(Entity<GravityAffectedComponent?> entity)
public void RefreshWeightless(Entity<GravityAffectedComponent?> entity, bool weightless)
public bool EntityOnGravitySupportingGridOrMap(Entity<TransformComponent?> entity)
public bool EntityGridOrMapHaveGravity(Entity<TransformComponent?> entity)
```

Events / constants:

- `IsWeightlessEvent` — inventory-relayable; subscribers can force weightless (`Handled`)
- `WeightlessnessChangedEvent(bool Weightless)`
- `GravityChangedEvent` — grid/map gravity toggles
- `WeightlessAlert` = `"Weightless"` alert prototype id

`GetWeightless` (private) returns false for `BodyType.Static` / `Kinematic`. Call `RefreshWeightless` whenever parent, body type, or grid gravity changes.

## Fish-specific notes

Fish cuff breakout (`SharedCuffableSystem.Fish`) sets `BreakOnWeightlessMove = false` on the self-breakout `DoAfterArgs`. Do not “fix” floating cancel by changing gravity; fix the do-after args. Performance Guardian uses `pg.*` CVars on `FishCCVars` when diagnosing physics/atmos spikes that can include gravity generators under load (`ss14-cvars-system`).

## MUST

1. Use `IsWeightless` / `RefreshWeightless` instead of reading grid `GravityComponent` by hand from gameplay code.
2. Raise or listen for `WeightlessnessChangedEvent` when a tool must react to entering zero-g.
3. Call `RefreshWeightless` after anything that overrides gravity (anti-gravity clothing, generators, parent change).

## MUST NOT

1. Treat weightlessness as a client-only visual — shared owns status; alerts sync from it.
2. Cancel cuff breakout solely because `BreakOnWeightlessMove` defaults true — Fish cuff args set it false.
3. Invent a `StartWeightless` API; refresh is the public mutation path.

## Related skills

- `ss14-doafter-system` — `BreakOnWeightlessMove`, cuff breakout id
- `ss14-physics-system` — body types, shoves, throwing impulses
- `ss14-shuttles` — FTL / grid gravity while flying
- `ss14-clothing` — `AntiGravityClothingSystem`
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent gravity APIs

## Antipatterns

- Ignoring `IsWeightlessEvent` subscribers that force weightless (clothing, movement ignore).
- Assuming every grid has gravity generators online.
- Skipping `RefreshWeightless` after reparenting a mob onto a shuttle without gravity.
- Using obsolete client popup helpers when reporting weightless state; prefer `PopupEntity`.
