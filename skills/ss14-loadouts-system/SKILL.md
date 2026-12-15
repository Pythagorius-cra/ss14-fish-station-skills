---
name: ss14-loadouts-system
description: "roleLoadout, loadoutGroup, and loadout prototypes, plus Fish IPC role-module prototypes. Use when changing what a job or species spawns with."
type: knowledge
lifecycle: active
---

# Loadouts

The preference graph is three prototype layers: `roleLoadout` → `loadoutGroup` → `loadout`. Selected player data is `RoleLoadout` (not a mob component). Clothing gear helpers also exist on `Content.Shared/Clothing/LoadoutSystem.cs`. IPC modules are **not** clothing loadout groups (`ss14-ipc-borg-modules`).

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Preferences/Loadouts/RoleLoadoutPrototype.cs` | Role → groups |
| `Content.Shared/Preferences/Loadouts/RoleLoadout.cs` | Selected loadout data |
| `Content.Shared/Preferences/Loadouts/LoadoutGroupPrototype.cs` | Group options |
| `Content.Shared/Preferences/Loadouts/LoadoutPrototype.cs` | One item option |
| `Content.Shared/Preferences/Loadouts/Loadout.cs` | Selected entry |
| `Content.Shared/Preferences/Loadouts/Effects/*.cs` | Species/sex/job/points effects |
| `Content.Shared/Clothing/LoadoutSystem.cs` | Equip helpers |
| `Content.Shared/_Sunrise/Loadouts/LoadoutSystem.Sunrise.cs` | Sunrise |
| `Content.Server/_Sunrise/SponsorLoadout/SponsorLoadoutSystem.cs` | Sponsor loadouts |
| `Content.IntegrationTests/Tests/_Fish/Loadouts/FishCentcommMedicalDoctorPdaTest.cs` | Fish PDA test (#656) |

## Public API

From `RoleLoadout`:

```csharp
public RoleLoadout Clone()
public void EnsureValid(HumanoidCharacterProfile profile, ICommonSession session, IDependencyCollection collection, string[] sponsorPrototypes)
public void SetDefault(HumanoidCharacterProfile? profile, ICommonSession? session, IPrototypeManager protoManager, string[] sponsorPrototypes, bool force = false)
public bool IsValid(HumanoidCharacterProfile profile, ICommonSession? session, ProtoId<LoadoutPrototype> loadout, IDependencyCollection collection, string[] sponsorPrototypes, out FormattedMessage? reason)
public bool AddLoadout(ProtoId<LoadoutGroupPrototype> selectedGroup, ProtoId<LoadoutPrototype> selectedLoadout, IPrototypeManager protoManager)
public bool RemoveLoadout(ProtoId<LoadoutGroupPrototype> selectedGroup, ProtoId<LoadoutPrototype> selectedLoadout, IPrototypeManager protoManager)
```

`RoleLoadoutPrototype.Groups` is `List<ProtoId<LoadoutGroupPrototype>>`, optional `Points`, optional `NameDataset`, `CanCustomizeName`. `minLimit` on a group makes an item mandatory. Effects include `SpeciesLoadoutEffect`, `SexLoadoutEffect`, `JobRequirementLoadoutEffect`, `PointsCostLoadoutEffect`, `GroupLoadoutEffect`.

## Fish-specific notes

IPC modules install into `FishIpcModuleHost` (`maxModules: 4`, tag `FishIpcModule`) — not a clothing slot. **PR #683** (`FishIpcRoleModuleLoadoutPrototype`, ERT/NukeOps `role_loadouts.yml`) is **not merged**. Do not describe those role loadouts as master behavior. Check whether `Content.Shared/_Fish/Ipc/FishIpcRoleModuleLoadoutPrototype.cs` exists before citing it. `FishIpcModuleEmpScreen` entity is in `modules.yml`; job-specific grant of that module is the open PR. Fish job gear must not be added only under Sunrise sponsor loadouts. Do not claim open `#681` as merged either.

## MUST

1. Validate selections with `EnsureValid` / `IsValid` before spawn equip.
2. Keep hidden jobs on `startingGear` when `setPreference: false`; do not invent editor loadouts for `editorHidden` departments unless shown in preferences.
3. Use Fish id prefixes for new Fish loadout prototypes.

## MUST NOT

1. Describing `#683` IPC role-module loadouts as master.
2. Spawning a module via `startingGear` and also inserting into `FishIpcModuleHost` (duplicate reject).
3. Treating `RoleLoadout.Points` as IPC battery charge (`FishIpc.drainPerSecond` is separate).

## Related skills

- `ss14-fish-ipc-role-modules` — OPEN PR #683 draft
- `ss14-preferences` — profiles / spawn
- `ss14-ipc-borg-modules` — module host
- `ss14-clothing` — inventory equip
- `ss14-species` — species loadout effects
- `ss14-yaml-prototypes` — prototype ids
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — open PR claims
- `ss14-skill-evals` — router eval scenarios

## Antipatterns

- Pointing a Fish `roleLoadout` at a vanilla `loadoutGroup` and editing that vanilla group.
- Raising `maxModules` in YAML without updating enforcement constants.
- Mixing sponsor Sunrise paths into required Fish job gear.
