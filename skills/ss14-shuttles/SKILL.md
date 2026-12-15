---
name: ss14-shuttles
description: "Shuttle FTL checks, docking, and Fish Obr call arrival. Use when a shuttle console, FTL whitelist, or emergency shuttle changes."
type: knowledge
lifecycle: active
---

# Shuttles

FTL is `Content.Server/Shuttles/Systems/ShuttleSystem.FasterThanLight.cs` on the partial `ShuttleSystem`. The comment on `CanFTL` says it blocks protected shuttles such as the emergency shuttle.

```csharp
public bool CanFTL(EntityUid shuttleUid, [NotNullWhen(false)] out string? reason)
```

Failures:

| Condition | Reason loc id |
| --- | --- |
| Entity already has `FTLComponent` | `shuttle-console-in-ftl` |
| `PhysicsComponent.Mass` is above `FTLMassLimit` when that limit is `> 0` | `shuttle-console-mass` |
| `PreventPilotComponent` or `PreventFTLComponent` | `shuttle-console-prevent` |
| `ConsoleFTLAttemptEvent` cancelled | `ev.Reason` |

The event is raised with `broadcast: true` (`RaiseLocalEvent(shuttleUid, ref ev, true)`). A Fish rule that must block FTL subscribes to `ConsoleFTLAttemptEvent` and sets `Cancelled` plus `Reason`. Do not special-case shuttle prototype ids inside `CanFTL`.

Other methods on the same partial:

- `TryAddFTLDestination` (two overloads: whitelist-free, and `requireDisk` / `beaconsOnly`)
- `SetFTLWhitelist`
- `RemoveFTLDestination`
- `FTLToCoordinates` moves without the console checks and travels through the hyperspace map while the timer runs
- `FTLToDock`, `TryFTLDock`, `FTLDock`
- `TryFTLProximity` for a target entity or coordinates

`FTLComponent` is `Content.Shared/Shuttles/Components/FTLComponent.cs`. Sunrise adds `FTLComponent.Sunrise.cs`. `PreventFTLComponent` is the shared block.

## Fish call consoles

`Content.Server/_Fish/ObrCall/ObrCallSystem.cs` plus `ObrCallSystem.Arrival.cs` and `ObrCallSystem.Cryo.cs` place the called shuttle and cryo pods. The client window is `Content.Client/_Fish/ObrCall/ObrCallWindow.xaml` and `ObrCallBoundUserInterface.cs`. Tests are `Content.IntegrationTests/Tests/_Fish/ObrCall/ObrCallIntegrationTests.cs`.

PR #626 added the shuttle-versus-cryo toggle on the Central Command call console. The arrival partial is where that choice is applied. Do not duplicate the FTL mass check there. Call `CanFTL` or raise `ConsoleFTLAttemptEvent`.

Docking config objects are what `FTLDock` consumes (`DockingConfig`). A test that only asserts the console UI state has not proved the grid moved. `ObrCallIntegrationTests` is the pattern for the full path.

## Related skills

- `ss14-mapping` — FloorTransparent, enableGridCollision
- `ss14-physics-system` — PreventCollideEvent, shoves, throwing
- `ss14-atmos-system` — AtmosphereSystem, vents, grid welding
- `ss14-power-apc` — ApcSystem, ObrNadzor blackout set

## Antipatterns

- Teleporting a grid with `SharedTransformSystem.SetCoordinates` and calling it FTL. `FTLToCoordinates` is the method that uses the hyperspace map.
- Ignoring `PreventFTLComponent` because the console UI still shows the button. `CanFTL` is the authority.
- Starting a second FTL while `FTLComponent` is present. The reason string is `shuttle-console-in-ftl`.
- Putting emergency-shuttle protection in a Fish partial as a prototype id list. `PreventFTLComponent` already exists.
