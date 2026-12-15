---
name: ss14-physics-system
description: "Content-side physics on the Fish engine pin: broadphase, PreventCollideEvent, throwing, and DisarmedEvent. Use when a collision, shove, or grid contact change is needed."
type: knowledge
lifecycle: active
---

# Physics

The solver is engine `SharedPhysicsSystem` in RobustToolbox at the submodule commit in `.gitmodules` (`36905986f6809420dbc78168fc494f91723d356b` when checked). Fish adds collision rules via events/fixtures on top — not by forking solver partials into Content. `AtmosphereSystem` and `SharedGunSystem` call into physics; new gameplay should not edit `SharedPhysicsSystem.Solver.cs`.

## Source of truth

| Path | Role |
| --- | --- |
| Robust `SharedPhysicsSystem` (submodule pin) | Solver |
| `Content.Shared/_Fish/Maps/GridTileCollisionSystem.cs` | Transparent tile collide filter |
| `Content.Shared/Maps/ContentTileDefinition.cs` | `EnableGridCollision` (Fish-edit, default true) |
| `Resources/Prototypes/_Fish/Tiles/transparent.yml` | `FloorTransparent` |
| `Content.IntegrationTests/Tests/_Fish/TransparentTileGridCollisionTest.cs` | Test |
| `Content.Shared/Throwing/ThrowingSystem.cs` | Content throw API |
| `Content.Shared/Movement/Pulling/Systems/PullingSystem.cs` | Pulling |
| Stamina / cuff Fish handlers | `DisarmedEvent` shove |

## Public API

Content-facing patterns:

- Subscribe to `PreventCollideEvent` (Fish grid-tile filter uses this; `DenseBlockerMask` = `CollisionGroup.FullTileMask`).
- Gun path: `Physics.SetLinearVelocity` when inheriting shooter velocity onto projectiles.
- Throws: `ThrowingSystem.TryThrow` (see `ss14-throwing`).
- Pulls: `PullingSystem`, not raw `LinearVelocity` writes.
- Shoves: `DisarmedEvent` handled by `SharedStaminaSystem` then Fish cuff interrupt (`ss14-combat-damage`).

`GridTileCollisionSystem` depends on `SharedMapSystem`, `SharedTransformSystem`, `SharedBroadphaseSystem`, `TurfSystem`.

## Fish-specific notes

Tiles with `enableGridCollision: false` stay on the map; only grid-grid collide is filtered — walls/closed airlocks still block. Cuff breakout interrupt requires `DisarmedEvent.Handled` after stamina (`UnhandledDisarm_DoesNotInterruptBreakout`). Sunrise throw modifiers: `ThrowingSystem.Modifiers.cs`. Do not invent a third Fish throw system.

## MUST

1. Prefer `PreventCollideEvent` / existing fixtures over rewriting grid fixture generation.
2. Use `TryThrow` / `PullingSystem` for throw/pull gameplay.
3. Keep shove→cuff coupling on handled `DisarmedEvent` (server-only cancel).

## MUST NOT

1. Generating new grid fixtures solely for transparent tiles.
2. Setting `EnableGridCollision` false and deleting tile physics.
3. Calling `SetLinearVelocity` from predicted shared handlers without the gun system's structure (jitter).

## Related skills

- `ss14-throwing` — `TryThrow` / casing eject
- `ss14-combat-damage` — `DisarmedEvent` / damage
- `ss14-mapping` — FloorTransparent
- `ss14-shuttles` — FTL / docking
- `ss14-buckle` — vs pulling
- `ss14-projectiles` — inherited velocity
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — engine pin / collide myths
- `ss14-bugfix-patterns` — cuff shove fixes

## Notes for agents

- Re-read the Robust `.gitmodules` pin before documenting solver internals.
- Transparent tile tests live under `_Fish` integration tests — follow that pattern.
- Cross-link `ss14-mapping` and `ss14-shuttles` for grid contact bugs.

## Antipatterns

- Cancelling cuff logic on every collision — only handled disarm on the server.
- Editing engine solver files for a Content rule.
