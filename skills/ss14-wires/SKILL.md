---
name: ss14-wires
description: "SharedWiresSystem and the IPC wire-interface module. Use when a hackable panel or wire layout changes."
type: knowledge
lifecycle: active
---

# Wires

`Content.Shared/Wires/SharedWiresSystem.cs` is the panel. `FishIpcModuleWireInterface` is an IPC module whose YAML says examining a panel reports open or closed, with `passiveDrainPerSecond: 0.1`, and it is toggleable through `FishIpcModulePowerToggle`.

The module does not replace `SharedWiresSystem`. It reports state. Cutting a wire still goes through the wires system.

`FishIpc` self-unlock of the chassis is `SharedFishIpcSystem`, which injects `LockSystem`. A wire that opens a lock should call the lock or wires API, not set `LockComponent` fields from the module.

Device linking is a different system. A wire pulse and a device-link signal are not interchangeable.

## Related skills

- `ss14-doors` — DoorSystem and bolts
- `ss14-access` — AccessReaderSystem.IsAllowed
- `ss14-ipc-borg-modules` — FishIpcModuleHost maxModules:4 vs BorgModule
- `ss14-device-linking` — signals vs pipes and power

## Antipatterns

- Adding wire actions by editing `CanInsertModule`. Insertion only decides whether the board fits.
- Draining the APC `MaxLoad` for the 0.1 J/s module cost. That cost is `FishIpcModule.passiveDrainPerSecond` on the IPC battery.
- Predicting a wire cut with `IRobustRandom` for which wire is hit. Use `RandomPredictedSystem` if both sides roll, or roll on the server.
