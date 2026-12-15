---
name: ss14-explosions
description: "ExplosionSystem.QueueExplosion and the grid processing partials. Use when a bomb, grenade, or atmospheric release explodes."
type: knowledge
lifecycle: active
---

# Explosions

Server `ExplosionSystem` queues and processes explosions. Nuke detonation calls `QueueExplosion` then deletes the bomb (`ss14-nuke`). Grenade systems and airtight partials live beside the explosion system.

## Timeless rules

1. **Prefer `QueueExplosion` / `TriggerExplosive`** over ad-hoc damage spheres.
2. **Intensity helpers** (`RadiusToIntensity` / `IntensityToRadius`) own radius↔intensity math — do not hardcode parallel formulas.
3. **Nuke order:** queue explosion, then delete the bomb (`ss14-nuke`) — do not reimplement nuke boom in a Fish partial.
4. **Grenade systems stay beside ExplosionSystem** — do not fork a second processing loop.
5. **Prefer `PopupEntity`** near blast UI feedback; obsolete `PopupClient` is forbidden.

## How to re-verify

| Topic | Path / search |
| --- | --- |
| Queue / trigger / math | `Content.Server/Explosion/EntitySystems/ExplosionSystem.cs` |
| Shared virtuals | `Content.Shared/Explosion/EntitySystems/SharedExplosionSystem.cs` |
| Processing / grid / tile | `ExplosionSystem.Processing.cs`, `.GridMap.cs`, `.TileFill.cs`, `.Airtight.cs` |
| Nuke order | `ss14-nuke` — `QueueExplosion` then delete |
| Grenades | `ProjectileGrenadeSystem`, `ScatteringGrenadeSystem` |

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Server/Explosion/EntitySystems/ExplosionSystem.cs` | Queue / trigger / intensity math |
| `ExplosionSystem.Processing.cs` | Processing |
| `ExplosionSystem.GridMap.cs` | Grid map |
| `ExplosionSystem.TileFill.cs` | Tile fill |
| `ExplosionSystem.Airtight.cs` | Airtight interaction |
| `ExplosionSystem.CVars.cs` | Explosion CVars |
| `ProjectileGrenadeSystem.cs` / `ScatteringGrenadeSystem.cs` | Grenades |
| Shared explosive components under `Content.Shared/Explosion/` | Explosive data |

## Public API

```csharp
public override void TriggerExplosive(EntityUid uid, ExplosiveComponent? explosive = null, bool delete = true, float? totalIntensity = null, float? radius = null, EntityUid? user = null)
public float RadiusToIntensity(float radius, float slope, float maxIntensity = 0)
public float IntensityToRadius(float totalIntensity, float slope, float maxIntensity)
public override void QueueExplosion(EntityUid uid, /* type, intensity, slope, maxIntensity, ... */)
public void QueueExplosion(MapCoordinates epicenter, /* ... */)
```

Intensity helpers convert between radius and total intensity using slope / max intensity caps. Prefer `QueueExplosion` over ad-hoc damage spheres.

## Fish-specific notes

Nuke uses `NukeSystem.ActivateBomb` → `QueueExplosion` with component intensity fields. Do not reimplement nuke boom math in a Fish partial. Atmos releases that explode still go through this system, not by deleting tiles in LINDA.

## MUST

1. Start blasts with `QueueExplosion` / `TriggerExplosive`.
2. Use `RadiusToIntensity` / `IntensityToRadius` for consistent sizing.
3. Let processing partials own tile/entity damage — do not double-apply damage in the caller after queueing.

## MUST NOT

1. Calling `Del` on the epicenter before queueing if the component still owns intensity data (nuke deletes after queue — follow that order).
2. Client-predicted station-destroying explosions as authority.
3. Editing airtight explosion handling inside atmos LINDA for a grenade bug.

## Related skills

- `ss14-nuke` — arm/activate → explosion
- `ss14-projectiles` — grenade projectiles
- `ss14-atmos-system` — airtight / pressure side effects
- `ss14-combat-damage` — damage types applied
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent explosion APIs

## Notes for agents

- Grenade systems (`ProjectileGrenadeSystem`, `ScatteringGrenadeSystem`) queue through explosion APIs.
- Airtight partial handles breach interactions — do not delete tiles from content for a “boom”.
- Cross-link `ss14-nuke` when station nuke timing bugs are misfiled as generic explosions.

## Antipatterns

- Spawning visual-only boom entities and skipping `QueueExplosion`.
- Hardcoding intensity without reading `ExplosiveComponent` fields.
- Using obsolete `PopupClient` near blast UI; prefer `PopupEntity`.
