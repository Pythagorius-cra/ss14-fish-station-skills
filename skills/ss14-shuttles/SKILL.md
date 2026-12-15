---
name: ss14-shuttles
description: "Shuttle FTL checks, docking, and Fish Obr call arrival. Use when a shuttle console, FTL whitelist, or emergency shuttle changes."
type: knowledge
lifecycle: active
---

# Shuttles

FTL is `ShuttleSystem` (FasterThanLight partial) on the server. Shared helpers include `SharedShuttleSystem` (`CanFTLTo`, IFF draw, beacon map checks). Fish Obr call consoles place called shuttles via `ObrCallSystem` — call public FTL APIs instead of teleporting grids.

## Timeless rules

1. Gate FTL with `CanFTL` / `ConsoleFTLAttemptEvent`, not prototype-id special cases inside `CanFTL`.
2. Move grids with `FTLToCoordinates` / dock APIs (hyperspace map), not raw `SetCoordinates`.
3. Use `PreventFTLComponent` for protected shuttles (e.g. emergency) — not a Fish partial list of prototype ids when the component exists.
4. Do not start a second FTL while `FTLComponent` is present.
5. Transparent tile collision is not FTL prevention (`ss14-mapping`).

## How to re-verify

| Piece | Path / search |
| --- | --- |
| FTL travel / CanFTL | `Content.Server/Shuttles/Systems/ShuttleSystem.FasterThanLight.cs` |
| Shared helpers | `Content.Shared/Shuttles/Systems/SharedShuttleSystem.cs` |
| In-FTL state | `Content.Shared/Shuttles/Components/FTLComponent.cs` (Sunrise notes may be comments/`// Sunrise-Edit` on this file — **there is no separate `FTLComponent.Sunrise.cs` on master**; re-list folder if that changes) |
| Shuttle CVars | `Content.Shared/CCVar/CCVars.Shuttle.cs` |
| Fish Obr call | `Content.Server/_Fish/ObrCall/ObrCallSystem.cs` (+ Arrival / Cryo partials) |
| Client UI | `Content.Client/_Fish/ObrCall/ObrCallWindow.xaml` |
| Tests | `Content.IntegrationTests/Tests/_Fish/ObrCall/ObrCallIntegrationTests.cs` |
| Called shuttle marker | `Content.Shared/_Fish/ObrCall/ObrCalledShuttleComponent.cs` |
| Failure loc ids | `shuttle-console-in-ftl`, `shuttle-console-mass`, `shuttle-console-prevent` — re-`rg` in `CanFTL` |

## Public API (shape — re-read signatures)

```csharp
public bool CanFTL(EntityUid shuttleUid, out string? reason)
public void SetFTLWhitelist(Entity<FTLDestinationComponent?> entity, EntityWhitelist? whitelist)
public bool TryAddFTLDestination(/* overloads */)
public void RemoveFTLDestination(EntityUid uid)
public void FTLToCoordinates(/* ... */)
public void FTLToDock(/* ... */)
public bool TryFTLDock(/* overloads */)
public bool TryFTLProximity(/* entity or coordinates overloads */)
public StartEndTime GetStateTime(FTLComponent component)
```

From `SharedShuttleSystem`: `CanFTLTo`, `CanDraw`, `IsBeaconMap`, `CanFTLBeacon`, `GetFTLRange`, `GetFTLBufferRange`, `FTLFree` — re-read before documenting.

`CanFTL` failure reasons (re-verify): already has `FTLComponent`; mass above `FTLMassLimit` when limit `> 0`; `PreventPilotComponent` / `PreventFTLComponent`; cancelled `ConsoleFTLAttemptEvent`.

## Fish-specific notes

Obr call arrival/cryo toggles live in Fish Obr call partials — do not duplicate the FTL mass check there; call `CanFTL` or raise `ConsoleFTLAttemptEvent`. ObrNadzor blackouts/power are separate (`ss14-obr-nadzor`, `ss14-power-apc`).

## MUST

1. Gate with `CanFTL` / attempt event.
2. Move grids via FTL/dock APIs.
3. Protect emergency/critical shuttles with `PreventFTLComponent`.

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
- `ss14-mind` — cryo / mind transfer interactions
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent FTL APIs

## Antipatterns

- Asserting only console UI state without proving the grid moved.
- Ignoring `PreventFTLComponent` because the UI still shows the button.
- Mixing Obr call cryo placement with mind transfer without `ss14-mind`.
