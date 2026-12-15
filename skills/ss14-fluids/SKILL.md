---
name: ss14-fluids
description: "SharedPuddleSystem spill, evaporation, and overflow from chemistry. Use when a puddle, spill, or evaporation change is needed."
type: knowledge
lifecycle: active
---

# Fluids

Puddles and spills are `SharedPuddleSystem`. Chemistry overflow (`TryMixAndOverflow`) becomes world fluid through spill APIs — do not delete overflow solutions (`ss14-chemistry`). Tile reactions run via `DoTileReactions`.

## Timeless rules

1. Create world puddles through `TrySpillAt` / `TrySplashSpillAt` — not empty puddle prototypes hoping reagents appear.
2. Chemistry overflow must keep the overflow `Solution` for spill; deleting it loses reagents.
3. Tile reagent reactions go through `DoTileReactions`, not ad-hoc tile mole edits.
4. Evaporation and slip are puddle-system concerns — not mob `TemperatureSystem` and not atmos wetness alone (`ss14-temperature`, `ss14-atmos-system`).
5. Prefer `PopupEntity` for player-facing spill fails (obsolete `PopupClient` / `PopupPredicted`).

## How to re-verify

| Piece | Path / search |
| --- | --- |
| Spill / puddle API | `Content.Shared/Fluids/SharedPuddleSystem.cs` — `TrySpillAt`, `TrySplashSpillAt`, `DoTileReactions` |
| Spillable comps | `Content.Shared/Fluids/` |
| Server puddle impl | `Content.Server/Fluids/EntitySystems/PuddleSystem*.cs` |
| Absorbent / spray / smoke | sibling systems under `Content.Server/Fluids/EntitySystems/` |
| Chemistry overflow source | `TryMixAndOverflow` callers → spill (`ss14-chemistry`) |

## Public API (shape — re-read signatures)

```csharp
public void DoTileReactions(TileRef tileRef, Solution solution)
public abstract bool TrySplashSpillAt(/* Spillable / EntityUid overloads */)
public abstract bool TrySpillAt(EntityCoordinates coordinates, Solution solution, out EntityUid puddleUid, bool sound = true)
public abstract bool TrySpillAt(EntityUid uid, Solution solution, out EntityUid puddleUid, bool sound = true, /* ... */)
public abstract bool TrySpillAt(TileRef tileRef, Solution solution, out EntityUid puddleUid, bool sound = true, /* ... */)
```

## MUST

1. Spill via `TrySpillAt` / `TrySplashSpillAt` and handle `puddleUid`.
2. Feed chemistry overflow into spill, not `QueueDel` on the overflow solution.
3. Run tile reactions through `DoTileReactions` when touching tiles.

## MUST NOT

1. Spawning puddle prototypes with empty solutions and hoping reagents appear.
2. Treating puddle evaporation as mob temperature damage.
3. Client-authoritative station-wide fluid sim.

## Related skills

- `ss14-chemistry` — overflow / solutions
- `ss14-temperature` — ≠ puddle heat
- `ss14-atmos-system` — tile air ≠ puddles
- `ss14-medical` — reagent spills / cleanup
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent spill APIs

## Antipatterns

- Ignoring `puddleUid` out and leaking orphan solutions.
- “Fixing” wet floors by editing atmos moles alone.
