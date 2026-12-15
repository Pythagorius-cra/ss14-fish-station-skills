---
name: ss14-power-apc
description: "APC breakers, ApcComponent load limits, and the ObrNadzor blackout that toggles APC state. Use when ship power, APC UI, or a station blackout changes."
type: knowledge
lifecycle: active
---

# Power and APCs

`Content.Server/Power/EntitySystems/ApcSystem.cs` says an APC is a wall battery and breaker that steps MV down to LV. It depends on `AccessReaderSystem`, `EmagSystem`, `SharedAppearanceSystem`, `SharedAudioSystem`, and `UserInterfaceSystem`.

Public methods:

- `ApcToggleBreaker`
- `UpdateApcState`
- `UpdateUIState`

`ApcToggleMainBreakerAttemptEvent` is a record struct with `Cancelled`. Subscribe to cancel a breaker toggle instead of replacing `ApcToggleBreaker`.

`Content.Server/Power/Components/ApcComponent.cs`:

- `MainBreakerEnabled` defaults to true. The data field is `enabled`.
- `MaxLoad` defaults to `20e3f` watts. Past that, a timer runs.
- `TripTime` defaults to 3 seconds of continuous overload.
- `HighPowerThreshold` is `0.9f`.
- `VisualsChangeDelay` is one second. Charge-state changes update immediately. Load visuals wait for the delay.
- `OnReceiveMessageSound` defaults to `/Audio/Machines/machine_switch.ogg`.

The client UI type is `Content.Client/Power/APC/ApcBoundUserInterface.cs`.

The network solver is `Content.Server/Power/EntitySystems/PowerNetSystem.cs`. SMES is `Content.Server/Power/SMES/SmesSystem.cs`. AME is `Content.Server/Ame/EntitySystems/AmeControllerSystem.cs`. Solar is `Content.Server/Solar/EntitySystems/PowerSolarSystem.cs`. The particle accelerator is `Content.Server/ParticleAccelerator/EntitySystems/ParticleAcceleratorSystem.cs`. Singularity is `Content.Server/Singularity/EntitySystems/SingularitySystem.cs`. Those are separate machines on the same net. An APC bug is not a reason to edit `PowerNetSystem` unless the net itself is wrong.

## Fish blackout

Full console map: `ss14-obr-nadzor`. `ObrNadzorSystem.Blackout.cs` disables APCs and stores the set. `RestoreBlackout` iterates that set, skips entities that no longer exist, and uses the APC component query before turning them back on. It does not call `ApcToggleBreaker` for every APC on the map. A second takeover while a blackout is active is why `TryStartTakeover` checks `_blackoutStates` before playing the sound again.

IPC `FishIpcModuleApcAdapter` says it multiplies APC charge do-after time by `0.55` and draws `0.2` J/s. That multiplier belongs to the module system, not to `ApcComponent.MaxLoad`.

PR #734 (`Feature/small fix apc`) was closed without merge. Do not cite it as APC behavior.

## Receiving power

Devices that need the APC net use `ApcPowerReceiver`. `Content.Server/Power/EntitySystems/ActivatableUIRequiresPowerSystem.cs` closes a UI when power is lost. A new console that must die in the nadzor blackout should use that receiver. The nadzor console itself is the thing causing the blackout, so it must not depend on the station LV net it is shutting off.

## MUST

1. Toggle breakers through `ApcToggleBreaker` / cancel via `ApcToggleMainBreakerAttemptEvent`.
2. After mutating `MainBreakerEnabled`, call `UpdateApcState` (and UI update as the system does).
3. ObrNadzor restore only the tracked APC set (`ss14-obr-nadzor`).

## MUST NOT

1. Cite `#734` as APC behavior.
2. Put IPC APC-adapter multipliers on `ApcComponent.MaxLoad`.
3. Power the oversight console from the LV net it blacks out.

## Related skills

- `ss14-obr-nadzor` — oversight console hub (#627)
- `ss14-announcements-system` — ObrNadzor sound vs TTS-off radio text
- `ss14-device-linking` — signals vs pipes and power
- `ss14-ipc-borg-modules` — FishIpcModuleHost maxModules:4 vs BorgModule
- `ss14-wires` — SharedWiresSystem, IPC wire module
- `ss14-skill-router` — symptom → skill entry map
- `ss14-anti-hallucination` — known false claims agents must not invent

## Antipatterns

- Setting `MainBreakerEnabled` without `UpdateApcState`. The UI and last-charge fields stay stale.
- Restoring APCs that this blackout did not disable.
- Treating `MaxLoad` as battery joules. It is a watt trip threshold. `TripTime` is the duration.
- Editing Pow3r types in `Content.Server/Power/Pow3r` for a prototype watt change. Change `MaxLoad` on the prototype.
