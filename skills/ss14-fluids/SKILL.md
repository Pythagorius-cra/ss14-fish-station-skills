---
name: ss14-fluids
description: "SharedPuddleSystem spill, evaporation, and overflow from chemistry. Use when a puddle, spill, or evaporation change is needed."
type: knowledge
lifecycle: active
---

# Fluids

Puddles and spills are `SharedPuddleSystem`. Chemistry overflow (`TryMixAndOverflow`) becomes world fluid through spill APIs — do not delete overflow solutions (`ss14-chemistry`). Tile reactions run via `DoTileReactions`.

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Fluids/SharedPuddleSystem.cs` | Spill / puddle API |
| Puddle / spillable components under `Content.Shared/Fluids/` | Components |
| Server puddle systems | Server spill impl |
| Chemistry solution systems | Overflow source |

## Public API

```csharp
public void DoTileReactions(TileRef tileRef, Solution solution)
public abstract bool TrySplashSpillAt(Entity<SpillableComponent?> entity, /* ... */)
public abstract bool TrySplashSpillAt(EntityUid entity, /* ... */)
public abstract bool TrySpillAt(EntityCoordinates coordinates, Solution solution, out EntityUid puddleUid, bool sound = true)
public abstract bool TrySpillAt(EntityUid uid, Solution solution, out EntityUid puddleUid, bool sound = true, /* ... */)
public abstract bool TrySpillAt(TileRef tileRef, Solution solution, out EntityUid puddleUid, bool sound = true, /* ... */)
```

## Fish-specific notes

Evaporation and slip interactions stay on puddle systems — not mob `TemperatureSystem` (`ss14-temperature`). Atmos tile wetness is not a substitute for puddle entities.

## MUST

1. Create puddles with `TrySpillAt` / `TrySplashSpillAt`.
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

## Notes for agents

- Evaporation and slip are puddle concerns; do not “fix” wet floors by editing atmos moles alone.
- Chemistry `TryMixAndOverflow` must keep the overflow solution for spill — deleting it loses reagents.
- Cross-link `ss14-skill-router` when a spill bug is mis-routed to atmos.

## Antipatterns

- Ignoring `puddleUid` out and leaking orphan solutions.
- Using obsolete `PopupClient` for spill fails; prefer `PopupEntity`.

## Cross-checks

- Route via `ss14-skill-router` when the symptom is ambiguous.
- Refuse invented APIs with `ss14-anti-hallucination`.
- Prefer `PopupEntity` over obsolete `PopupClient` in fail paths.
