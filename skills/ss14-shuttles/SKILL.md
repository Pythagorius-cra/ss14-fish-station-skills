---
name: ss14-shuttles
description: "Shuttle FTL checks, docking, and Fish Obr call arrival. Use when a shuttle console, FTL whitelist, or emergency shuttle changes."
type: knowledge
lifecycle: active
---

# Shuttles

FTL is `ShuttleSystem` (FasterThanLight partial) on the server. Shared helpers include `SharedShuttleSystem` (`CanFTLTo`, IFF draw, beacon map checks). Fish Obr call consoles place called shuttles via `ObrCallSystem` — call public FTL APIs instead of teleporting grids.

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Server/Shuttles/Systems/ShuttleSystem.FasterThanLight.cs` | `CanFTL`, FTL travel |
| `Content.Shared/Shuttles/Systems/SharedShuttleSystem.cs` | Shared FTL/IFF helpers |
| `Content.Shared/Shuttles/Components/FTLComponent.cs` | In-FTL state |
| `Content.Shared/Shuttles/Components/FTLComponent.Sunrise.cs` | Sunrise FTL fields |
| `Content.Shared/CCVar/CCVars.Shuttle.cs` | Shuttle CVars |
| `Content.Server/_Fish/ObrCall/ObrCallSystem.cs` | Call console |
| `ObrCallSystem.Arrival.cs` / `ObrCallSystem.Cryo.cs` | Arrival / cryo |
| `Content.Client/_Fish/ObrCall/ObrCallWindow.xaml` | Client UI |
| `Content.IntegrationTests/Tests/_Fish/ObrCall/ObrCallIntegrationTests.cs` | Integration tests |
| `Content.Shared/_Fish/ObrCall/ObrCalledShuttleComponent.cs` | Called shuttle marker |

## Public API

From `ShuttleSystem` FTL partial:

```csharp
public bool CanFTL(EntityUid shuttleUid, out string? reason)
public void SetFTLWhitelist(Entity<FTLDestinationComponent?> entity, EntityWhitelist? whitelist)
public bool TryAddFTLDestination(MapId mapId, bool enabled, out FTLDestinationComponent? component)
public bool TryAddFTLDestination(MapId mapId, bool enabled, bool requireDisk, bool beaconsOnly, out FTLDestinationComponent? component)
public void RemoveFTLDestination(EntityUid uid)
public void FTLToCoordinates(/* ... */)
public void FTLToDock(/* ... */)
public bool TryFTLDock(/* overloads */)
public void FTLDock(Entity<TransformComponent> shuttle, DockingConfig config)
public bool TryFTLProximity(/* entity or coordinates overloads */)
public StartEndTime GetStateTime(FTLComponent component)
```

`CanFTL` failure reasons: already has `FTLComponent` → `shuttle-console-in-ftl`; mass above `FTLMassLimit` (>0) → `shuttle-console-mass`; `PreventPilotComponent` / `PreventFTLComponent` → `shuttle-console-prevent`; cancelled `ConsoleFTLAttemptEvent` → `ev.Reason`. Event is raised with `broadcast: true`.

From `SharedShuttleSystem`: `CanFTLTo`, `CanDraw`, `IsBeaconMap`, `CanFTLBeacon`, `GetFTLRange`, `GetFTLBufferRange`, `FTLFree`.

## Fish-specific notes

PR #626 added shuttle-versus-cryo toggle on the Central Command call console — applied in the arrival partial. Do not duplicate the FTL mass check there; call `CanFTL` or raise `ConsoleFTLAttemptEvent`. `ObrCallIntegrationTests` is the full-path pattern. ObrNadzor blackouts/power are separate (`ss14-obr-nadzor`, `ss14-power-apc`).

## MUST

1. Gate FTL with `CanFTL` / `ConsoleFTLAttemptEvent`, not prototype-id special cases inside `CanFTL`.
2. Move grids with `FTLToCoordinates` / dock APIs (hyperspace map), not raw `SetCoordinates`.
3. Use `PreventFTLComponent` for protected shuttles (e.g. emergency).

## MUST NOT

1. Teleporting a grid with `SharedTransformSystem.SetCoordinates` and calling it FTL.
2. Starting a second FTL while `FTLComponent` is present.
3. Putting emergency-shuttle protection in a Fish partial as a prototype id list when `PreventFTLComponent` exists.

## Related skills

- `ss14-mapping` — grids / collision
- `ss14-physics-system` — mass / collide
- `ss14-atmos-system` — grid air after arrival
- `ss14-power-apc` — powered consoles
- `ss14-obr-nadzor` — CC call / oversight
- `ss14-cargo` — cargo shuttle trade
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent FTL APIs

## Antipatterns

- Asserting only console UI state without proving the grid moved.
- Ignoring `PreventFTLComponent` because the UI still shows the button.
- Mixing Obr call cryo placement with mind transfer without `ss14-mind`.
