---
name: ss14-loadouts-system
description: "roleLoadout, loadoutGroup, and loadout prototypes, plus Fish IPC role-module prototypes. Use when changing what a job or species spawns with."
type: knowledge
lifecycle: active
---

# Loadouts

The preference graph is three prototype types, documented as data on these classes:

- `Content.Shared/Preferences/Loadouts/RoleLoadoutPrototype.cs` — `Groups` is `List<ProtoId<LoadoutGroupPrototype>>`, optional `Points`, optional `NameDataset`, `CanCustomizeName`.
- `RoleLoadout` in `RoleLoadout.cs` is the selected data: `Role`, `SelectedLoadouts`, `EntityName`. It is `[NetSerializable, DataDefinition]`, not a component on the mob.
- A `loadout` prototype is one item in one slot. A `loadoutGroup` is the list of options for that slot. `minLimit` on the group is what makes an item mandatory.

The game repo skill `ss14-loadout-authoring` is the naming guide for `_Scp` / Sunrise copies. On Fish the same graph applies, with the Fish id prefix from `.agents/rules/ss14-codebase-prefix-detection.md`.

Hidden jobs stay on `startingGear` when `setPreference: false`. A department with `editorHidden: true` is not an editor loadout. Do not create a `roleLoadout` for a hidden role unless the job is actually shown in preferences.

## Fish IPC is not a loadout group

IPC modules are installed into `FishIpcModuleHost`, not into a clothing slot. `Resources/Prototypes/_Fish/Ipc/ipc.yml` sets `maxModules: 4` and whitelist tag `FishIpcModule`. The module entities are in `Resources/Prototypes/_Fish/Ipc/Modules/modules.yml`.

PR #683, which adds `FishIpcRoleModuleLoadoutPrototype` and `role_loadouts.yml` for ERT and NukeOps, is not merged. Do not describe those role loadouts as master behavior. `FishIpcModuleEmpScreen` the entity is already in `modules.yml`. The job-specific grant of that module is the open PR.

`Content.Shared/_Fish/Ipc/FishIpcRoleModuleLoadoutPrototype.cs` is not on master if the PR has not landed. Check the file before calling it.

The test that did land for a loadout-shaped job item is `Content.IntegrationTests/Tests/_Fish/Loadouts/FishCentcommMedicalDoctorPdaTest.cs` from PR #656, which gives the Central Command doctor a PDA.

Sponsor loadouts are Sunrise: `Content.Server/_Sunrise/SponsorLoadout/SponsorLoadoutSystem.cs` and `Content.Shared/_Sunrise/Loadouts/LoadoutSystem.Sunrise.cs`. Fish job gear should not be added only there.

## Related skills

- `ss14-preferences` — HumanoidCharacterProfile
- `ss14-ipc-borg-modules` — FishIpcModuleHost maxModules:4 vs BorgModule
- `ss14-clothing` — inventory slots, Fish visors
- `ss14-yaml-prototypes` — YAML prototypes, Fish ids, construction graphs

## Antipatterns

- Spawning a module with `startingGear` and also inserting it in `FishIpcModuleHost` during spawn. `CanInsertModule` will reject the duplicate prototype.
- Pointing a Fish `roleLoadout` at a vanilla `loadoutGroup` and editing that vanilla group.
- Raising `maxModules` in YAML and leaving `MaxModulesCapIsEnforced` on the old number.
- Treating `RoleLoadout.Points` as the IPC battery charge. Battery drain is `FishIpc.drainPerSecond` on the species entity.
