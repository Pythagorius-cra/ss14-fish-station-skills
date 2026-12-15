---
name: ss14-ipc-borg-modules
description: "Fish IPC species body, FishIpcModuleHost, and how that differs from cyborg BorgModuleComponent. Use when editing КПБ modules, battery drain, or borg hand offers."
type: knowledge
lifecycle: active
---

# IPC and borg modules

These are two different containers. IPC modules are `FishIpcModule` on a species mob. Cyborg modules are `BorgModuleComponent` on a chassis. `HandOfferSystem` blocks the borg path through `IsBorgModuleContent`. It does not special-case `FishIpcModule`.

## IPC body

`Resources/Prototypes/_Fish/Ipc/ipc.yml` on the IPC entity:

- `FishIpc` with `batteryPowered: true`, `drainPerSecond: 1`, charge thresholds `0.8`, `0.35`, `0.1`.
- `speedModifierThresholds` keys `10`, `2`, `1`, `0` map to modifiers `1`, `1`, `0.65`, `0.2`. The comment says speed stays human until the critical remainder.
- `FishIpcModuleHost.maxModules: 4`, whitelist tag `FishIpcModule`.
- `Respirator` asphyxiation damage and recovery are `0`, plus `RespiratorImmunity`, because the species does not breathe. `BaseSpeciesMob` still resolves `Respirator` when gear is equipped.
- `FishBatteryDrinker`, `FishWeldingHealable`, `FishDeadStartupButton`, `FishEmitBuzzWhileDamaged`.
- `EncryptionKeyHolder.keySlots: 4`.

`Content.Shared/_Fish/Ipc/SharedFishIpcSystem.cs` owns charge, speed, the battery and key slot, sleep, and self-unlock. The comment says the charge icon is client-handled `BorgBattery`. The client types are `Content.Client/_Fish/Ipc/FishIpcSystem.cs` and `Content.Client/_Fish/Ipc/Modules/FishIpcModuleSystem.cs`.

Species prototype data for random picks is `Content.Shared/_Fish/Ipc/SpeciesPrototype.Fish.cs`: `ExcludeFromRandomSpecies`.

## Insert rules

`Content.Shared/_Fish/Ipc/Modules/SharedFishIpcModuleSystem.cs` method `CanInsertModule`:

1. Container count is below `MaxModules`, else `fish-ipc-module-too-many`.
2. Whitelist passes, else `fish-ipc-module-whitelist-deny`.
3. The same entity prototype is not already inside, else `fish-ipc-module-duplicate`. Exclusion groups do not catch two copies of one prototype.
4. `ExclusionGroup` does not match an installed module, else `fish-ipc-module-exclusion`.
5. `FishIpcModuleInsertAttemptEvent` is not cancelled. It is raised on the host and on the module.

`InstallModule` returns immediately if `module.Installed` is already true.

Vision modules in `modules.yml` share `exclusionGroup: vision`: `FishIpcModuleMedHud`, `FishIpcModuleSecHud`, `FishIpcModuleMeson`, `FishIpcModuleNightVision`. The test is `ExclusionGroupBlocksSecondVisionModule`.

`FishIpcModuleToolHand` sets `FishIpcToolHandModule.toolPrototype: Omnitool`. Drain on that module is `passiveDrainPerSecond: 0.4`.

`FishIpcModuleEmpScreen` is a real prototype in `modules.yml` with `FishIpcEmpScreenModule`. Granting it automatically to ERT or NukeOps is PR #683 and is not merged. Do not add that grant while describing master.

## Borg chassis

`Content.Shared/Silicons/Borgs/SharedBorgSystem.cs` is the chassis system. The Fish partial `SharedBorgSystem.HandOffer.cs` adds `IsBorgModuleContent`. Client extras that did land include `Content.Client/_Fish/Silicons/Borgs/BorgSystem.Wreck.cs`, `BorgSystem.Rest.cs`, `BorgSwitchableTypeSystem.Mk2Visuals.cs`, and `Content.Server/_Fish/BorgRest/BorgRestSystem.cs`.

Tests: `BorgMk2UpgradeTest`, `BorgMk2VisualsTest`, `BorgNoFallComponentReplicationTest` under `Content.IntegrationTests/Tests/_Fish/Silicons/Borgs/`. IPC tests are the separate `Tests/_Fish/Ipc/` folder (`FishIpcModuleSystemTest`, `FishIpcMechanicsTest`, `FishIpcConnectedTest`, and the other `FishIpc*` files).

## Antipatterns

- Raising `maxModules` without editing `MaxModulesCapIsEnforced`.
- Calling `IsBorgModuleContent` to block an IPC omnitool. Different component.
- Removing `Respirator` from the IPC YAML. The comment says gear equip resolves it. The damage is zeroed instead.
- Treating #683's sealed syndicate battery as merged. `FishIpcSealedBatteryComponent` is part of that open PR. Confirm the file exists before using it.
