---
name: ss14-radiation
description: "RadiationSystem gridcast, sources, blockers, Geiger, and Fish RadiationImmunityComponent. Use when irradiation, rad collectors, or rad resistance change."
type: knowledge
lifecycle: active
---

# Radiation

Server `RadiationSystem` gridcasts from `RadiationSourceComponent` to receivers, applying `OnIrradiatedEvent`. Blockers and resistance live on containers/grids. Fish adds `RadiationImmunityComponent` (Creepium) that blocks **new** irradiation damage only.

## Timeless rules

1. Apply rads through `IrradiateEntity` / enabled sources — not by writing damage types as a rad shortcut without the event.
2. Toggle sources with `SetSourceEnabled` / `SharedRadiationSystem.SetIntensity`; mark receivers with `SetCanReceive`.
3. Respect blockers (`RadiationBlockerComponent`, `RadiationBlockingContainerComponent`) and grid resistance — do not bypass gridcast for “balance tweaks” in random systems.
4. Fish `RadiationImmunityComponent` is checked on `OnIrradiated` in `DamageableSystem.Events` (`Fish-edit`) — it does **not** heal existing rad damage.
5. Geiger UI/danger mapping is `GeigerSystem.RadsToLevel` — re-read thresholds; do not memorize.
6. Prefer `PopupEntity` if you add player-facing rad feedback; do not invent CI for rad tests.

## How to re-verify

| Piece | Path / search |
| --- | --- |
| Server rad | `Content.Server/Radiation/Systems/RadiationSystem.cs` — `IrradiateEntity`, `SetSourceEnabled`, `SetCanReceive` |
| Gridcast / blockers | `RadiationSystem.GridCast.cs`, `RadiationSystem.Blockers.cs` |
| Shared intensity | `Content.Shared/Radiation/Systems/SharedRadiationSystem.cs` — `SetIntensity` |
| Source / pulse | `RadiationSourceComponent`, `RadiationPulseSystem` |
| Geiger | `Content.Server/Radiation/Systems/GeigerSystem.cs` |
| Event | `Content.Shared/Radiation/Events/OnIrradiatedEvent.cs` |
| Fish immunity | `Content.Shared/_Fish/Radiation/Components/RadiationImmunityComponent.cs` |
| Damage hook | `rg RadiationImmunityComponent Content.Shared/Damage` |
| Collectors | `Content.Server/Singularity/EntitySystems/RadiationCollectorSystem.cs` |

## Source of truth

| Path | Role |
| --- | --- |
| `RadiationSystem.cs` (+ GridCast / Blockers / Cvar / Debug) | Gridcast update + public API |
| `SharedRadiationSystem.cs` | Shared source intensity |
| `RadiationSourceComponent.cs` | Emitters |
| `RadiationReceiverComponent.cs` | Can receive rays |
| `RadiationBlockerComponent.cs` / `RadiationBlockingContainerComponent.cs` | Attenuation |
| `RadiationGridResistanceComponent.cs` | Per-grid resistance |
| `GeigerSystem.cs` | Handheld / danger levels |
| `OnIrradiatedEvent` | Per-entity irradiation |
| `RadiationImmunityComponent.cs` (`_Fish`) | Full block of new irradiation |
| `DamageableSystem.Events.cs` | Fish-edit immunity check |

## Public API (shape — re-read signatures)

```csharp
public void IrradiateEntity(EntityUid uid, float radsPerSecond, float time, EntityUid? origin = null)
public void SetSourceEnabled(Entity<RadiationSourceComponent?> entity, bool val)
public void SetCanReceive(EntityUid uid, bool canReceive)
public void SetIntensity(Entity<RadiationSourceComponent?> entity, float intensity) // SharedRadiationSystem
public static GeigerDangerLevel RadsToLevel(float rads)
```

Event: `OnIrradiatedEvent(float FrameTime, float RadsPerSecond, EntityUid? Origin)`.

## Procedures

1. **Add source** — ensure `RadiationSourceComponent`; enable via `SetSourceEnabled`; tune with `SetIntensity`.
2. **Irradiate once** — `IrradiateEntity` (raises `OnIrradiatedEvent`).
3. **Immunity** — add/remove Fish `RadiationImmunityComponent`; do not clear accumulated damage there.
4. **Block / resist** — configure blocker comps / grid resistance; re-test gridcast.
5. **Collector** — singularity radiation collectors subscribe to `OnIrradiatedEvent` (`ss14-power-apc` generation notes).

## MUST

1. Irradiate through `IrradiateEntity` or enabled gridcast sources.
2. Treat Fish immunity as block-new-rads only.
3. Re-read Geiger / CVar update rate before hardcoding numbers.

## MUST NOT

1. Claiming immunity heals existing radiation damage.
2. Bypassing blockers by applying raw rad damage from unrelated systems without the event contract.
3. Inventing rad CI job names.

## Related skills


- `ss14-power-apc` — SMES / singularity / collectors on the power net
- `ss14-medical` — treating accumulated rad damage
- `ss14-chemistry` — reagents that grant immunity (e.g. Creepium) or heal rads
- `ss14-combat-damage` — damage pipeline after `OnIrradiated`
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent rad APIs

## Antipatterns

- Memorizing gridcast update rate — read `RadiationSystem.Cvar` / component defaults.
- Editing only client rad overlay for server dose changes.
