---
name: ss14-power-apc
description: "APC breakers, ApcComponent load limits, and the ObrNadzor blackout that toggles APC state. Use when ship power, APC UI, or a station blackout changes."
type: knowledge
lifecycle: active
---

# Power and APCs

An APC is a wall battery and breaker that steps MV down to LV (`ApcSystem`). Other machines (SMES, AME, solar, PA, singularity) share the net but are separate systems — an APC bug is not a reason to edit `PowerNetSystem` unless the net itself is wrong. Generation/storage bugs belong in those machine systems (see **Power generation** below), not a second skill hub.

## Timeless rules

1. Toggle breakers through `ApcToggleBreaker`; cancel attempts via `ApcToggleMainBreakerAttemptEvent`.
2. After mutating breaker state, follow the system's `UpdateApcState` / UI update path.
3. ObrNadzor blackout disables APCs on the station's largest grid that are currently on, **tracks that set**, and restores **only that set** (`ss14-obr-nadzor`).
4. Do not power the oversight console from the LV net it blacks out.
5. IPC APC-adapter multipliers belong to the module system — not `ApcComponent.MaxLoad`.
6. Closed PR `#734` is not APC behavior — re-check PR files before citing.

## How to re-verify

| Piece | Path / search |
| --- | --- |
| APC system | `Content.Server/Power/EntitySystems/ApcSystem.cs` — `ApcToggleBreaker`, `UpdateApcState`, `UpdateUIState` |
| Component defaults | `Content.Server/Power/Components/ApcComponent.cs` — `MainBreakerEnabled` / `enabled`, `MaxLoad`, `TripTime`, `HighPowerThreshold`, `VisualsChangeDelay` |
| Client UI | `Content.Client/Power/APC/ApcBoundUserInterface.cs` |
| Power net | `Content.Server/Power/EntitySystems/PowerNetSystem.cs` |
| Receivers / UI power | `ActivatableUIRequiresPowerSystem.cs` |
| Other machines | `SmesSystem`, `AmeControllerSystem`, `PowerSolarSystem`, `ParticleAcceleratorSystem`, `SingularitySystem` |
| Fish blackout | `Content.Server/_Fish/ObrNadzor/ObrNadzorSystem.Blackout.cs` — `BeginStationBlackout`, `RestoreBlackout` |
| Durations | console component `BlackoutDuration` / `OversightDelay` — **not** a memorized “~20s” |
| IPC adapter module | `rg ApcAdapter\|0\.55 Resources/Prototypes/_Fish/Ipc Content.Shared/_Fish/Ipc` |

## Source of truth

| Path | Role |
| --- | --- |
| `ApcSystem.cs` | Breaker toggle / state / UI |
| `ApcComponent.cs` | `MaxLoad`, trip / visual defaults |
| `PowerNetSystem.cs` | Net topology (edit only when net is wrong) |
| `ObrNadzorSystem.Blackout.cs` | Tracked APC blackout set |
| `ActivatableUIRequiresPowerSystem` | Close BUI on power loss |

### Current snapshot (re-read component defaults)

`MaxLoad`, `TripTime`, and visual delay values live on `ApcComponent` — treat numbers in chat as stale; open the component. Blackout duration lives on the ObrNadzor console component.

## Procedures

1. **Toggle breaker** — `ApcToggleBreaker`; honor cancel event; then `UpdateApcState` / `UpdateUIState`.
2. **Prototype watt change** — edit `MaxLoad` on the APC prototype; do not edit Pow3r types for a watt tweak.
3. **Blackout** — use ObrNadzor begin/restore; restore **only** the tracked set (`ss14-obr-nadzor`).
4. **IPC adapter** — change multipliers on the module proto/system, never on `ApcComponent.MaxLoad`.
5. **UI** — server pushes state; client BUI does not decide breaker success (`ss14-ui-hud`).

## Power generation (SMES / solar / AME / PA / singularity)

Prefer this section over a duplicate `ss14-power-generation` skill. Re-verify before editing:

| Machine | Path / search |
| --- | --- |
| SMES | `Content.Server/Power/SMES/SmesSystem.cs`, `Content.Shared/SMES/` |
| Solar | `Content.Server/Solar/EntitySystems/PowerSolarSystem.cs`, `PowerSolarControlConsoleSystem.cs` |
| AME | `Content.Server/Ame/EntitySystems/AmeControllerSystem.cs`, `AmeNodeGroup.cs` |
| Particle accelerator | `Content.Server/ParticleAccelerator/EntitySystems/ParticleAcceleratorSystem*.cs` (+ Wires) |
| Singularity | `Content.Server/Singularity/EntitySystems/SingularitySystem.cs`, containment field comps |
| Rad collectors | `RadiationCollectorSystem.cs` — `OnIrradiatedEvent` (`ss14-radiation`) |
| Fish containment alert | `Content.Server/_Fish/Singularity/ContainmentFieldAdminAlertSystem.cs` — hysteresis at 50% `PowerBuffer` (`ContainmentFieldChargeAlertLogic`) |

Timeless: fix generation in the machine system above; only touch `PowerNetSystem` when topology/net math is wrong. Fish containment admin alert is `_Fish/Singularity` — do not reinvent hysteresis in shared singularity code.

## MUST

1. `ApcToggleBreaker` / cancel event for toggles.
2. Update APC state/UI after mutations.
3. Restore only the tracked blackout APC set.

## MUST NOT

1. Cite `#734` as APC behavior.
2. Put IPC APC-adapter multipliers on `ApcComponent.MaxLoad`.
3. Power the oversight console from the LV net it blacks out.
4. Edit Pow3r types for a prototype watt change — change `MaxLoad` on the prototype.

## Related skills

- `ss14-obr-nadzor` — oversight console hub / blackout set
- `ss14-announcements-system` — oversight sound vs TTS
- `ss14-device-linking` — signals vs pipes and power
- `ss14-ipc-borg-modules` — APC adapter module
- `ss14-wires` — PA / machine wires
- `ss14-radiation` — collectors / irradiation feeding eng machinery
- `ss14-lighting` — unpowered fixtures after APC loss
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — `#734` / blackout myths

## Antipatterns

- Setting `MainBreakerEnabled` without updating APC state.
- Restoring APCs this blackout did not disable.
- Treating `MaxLoad` as battery joules — it is a watt trip threshold; `TripTime` is the duration.
- Memorizing blackout as “~20 seconds” — re-read console `BlackoutDuration` / `OversightDelay`.
- Duplicating SMES/solar/PA docs in a second skill instead of re-verifying paths above.
