---
name: ss14-emp
description: "SharedEmpSystem and the IPC EMP screen modifier. Use when an EMP pulse or EMP protection changes."
type: knowledge
lifecycle: active
---

# EMP

`Content.Shared/Emp/SharedEmpSystem.cs` is the pulse. `ApcSystem` already subscribes to EMP-related types. Read `ApcSystem.Initialize` before adding another APC subscriber so the breaker is not toggled twice.

IPC protection that exists on master is the module `FishIpcModuleEmpScreen` with component `FishIpcEmpScreenModule` and the modifier set `FishIpcEmpScreen` in `Resources/Prototypes/_Fish/Ipc/Damage/modifier_sets.yml`. The module draws power and is toggleable, like the other modules in `modules.yml`.

Giving that module to ERT and NukeOps automatically, plus a sealed syndicate battery, is PR #683 and is not merged. Spawn the module in a test the same way `MaxModulesCapIsEnforced` spawns `FishIpcModuleToolHand`. Do not add a role grant that the open PR owns.

`FishIpc` battery drain is separate. An EMP that empties a battery should go through the power cell or the IPC charge path in `SharedFishIpcSystem`, not by setting `drainPerSecond` for one tick.

## Related skills

- `ss14-ipc-borg-modules` — FishIpcModuleHost maxModules:4 vs BorgModule
- `ss14-power-apc` — ApcSystem, ObrNadzor blackout set
- `ss14-device-linking` — signals vs pipes and power

## Antipatterns

- Applying `FishIpcEmpScreen` to every species. It is a modifier set id on the module.
- Calling `ChangeDamage` for EMP energy drain. Energy is the battery. Damage is `DamageSpecifier`.
- Editing `SharedEmpSystem` to know about IPC. The module subscribes, or `FishIpcModuleInsertAttemptEvent` does.
