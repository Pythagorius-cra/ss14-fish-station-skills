---
name: ss14-physics-system
description: "Content-side physics on the Fish engine pin: broadphase, PreventCollideEvent, throwing, and DisarmedEvent. Use when a collision, shove, or grid contact change is needed."
type: knowledge
lifecycle: active
---

# Physics

The solver is engine `SharedPhysicsSystem` in RobustToolbox at the submodule commit in `.gitmodules`. Fish adds collision rules via events/fixtures on top — not by forking solver partials into Content.

## Timeless rules

1. Prefer `PreventCollideEvent` / existing fixtures over rewriting grid fixture generation for gameplay rules.
2. Use `TryThrow` / `PullingSystem` for throw/pull gameplay — not raw `LinearVelocity` from random systems.
3. Keep shove→cuff coupling on **handled** `DisarmedEvent` (server-only cancel).
4. Re-read the Robust `.gitmodules` pin before documenting solver internals or inventing engine APIs.
5. Transparent tiles filter grid-grid collide — they do not delete tile physics (`ss14-mapping`).

## How to re-verify

| Piece | Path / search |
| --- | --- |
| Engine pin | `.gitmodules` → `RobustToolbox` commit; engine `SharedPhysicsSystem` / `PreventCollideEvent` |
| Transparent collide filter | `Content.Shared/_Fish/Maps/GridTileCollisionSystem.cs` |
| Tile field | `Content.Shared/Maps/ContentTileDefinition.cs` — `EnableGridCollision` |
| Tile proto | `Resources/Prototypes/_Fish/Tiles/transparent.yml` |
| Tests | `Content.IntegrationTests/Tests/_Fish/TransparentTileGridCollisionTest.cs` |
| Throws | `Content.Shared/Throwing/ThrowingSystem.cs` (+ Sunrise modifiers if present) |
| Pulls | `Content.Shared/Movement/Pulling/Systems/PullingSystem.cs` |
| Shove / cuff | `rg DisarmedEvent Content.Shared` (stamina then Fish cuff) |

## Source of truth

| Path | Role |
| --- | --- |
| RobustToolbox `SharedPhysicsSystem` | Engine solver (pin via `.gitmodules`) |
| `Content.Shared/_Fish/Maps/GridTileCollisionSystem.cs` | Transparent tile grid-grid filter |
| `ContentTileDefinition.EnableGridCollision` | Tile stays on map; collision filtered |
| `ThrowingSystem.TryThrow` | Content throw API |
| `PullingSystem` | Pull / stop-pull |
| Stamina / Fish cuff | Handled `DisarmedEvent` chain |

## Content-facing patterns

- Subscribe to `PreventCollideEvent` (Fish grid-tile filter; dense blockers use `CollisionGroup.FullTileMask`).
- Gun path may `Physics.SetLinearVelocity` when inheriting shooter velocity — follow gun system structure to avoid prediction jitter (`ss14-projectiles`).
- Do not edit `SharedPhysicsSystem.Solver.cs` for a Content rule.

## Procedures

1. **Gameplay collide rule** — subscribe `PreventCollideEvent` or adjust fixtures; do not regenerate whole grid fixtures for one tile type.
2. **Transparent tiles** — set `EnableGridCollision: false` on the tile proto; filter stays in `GridTileCollisionSystem`; tile physics remain.
3. **Throw / pull** — `TryThrow` / `PullingSystem` only; re-verify signatures before documenting parameter names.
4. **Shove → cuff** — only **handled** server `DisarmedEvent` interrupts cuff breakout (`ss14-combat-damage`, `ss14-doafter-system`).
5. **Engine questions** — open the Robust commit pinned in `.gitmodules`; never invent engine method names from memory.

## MUST

1. Event/fixture-based Content rules.
2. `TryThrow` / pulling APIs for those verbs.
3. Handled `DisarmedEvent` for cuff interrupt coupling.

## MUST NOT

1. Generating new grid fixtures solely for transparent tiles.
2. Setting `EnableGridCollision` false and deleting tile physics.
3. Calling `SetLinearVelocity` from predicted shared handlers without the gun system's structure.

## Related skills

- `ss14-throwing` — `TryThrow` / casing eject
- `ss14-combat-damage` — `DisarmedEvent` / damage
- `ss14-mapping` — FloorTransparent
- `ss14-shuttles` — FTL / docking
- `ss14-buckle` — vs pulling
- `ss14-projectiles` — inherited velocity
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — engine pin / collide myths

## Antipatterns

- Cancelling cuff logic on every collision — only handled disarm on the server.
- Editing engine solver files for a Content rule.
- Treating `EnableGridCollision: false` as “delete this tile from physics” — the Fish filter keeps the tile on the map.
