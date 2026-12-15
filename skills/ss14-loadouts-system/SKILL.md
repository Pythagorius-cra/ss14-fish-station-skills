---
name: ss14-loadouts-system
description: "roleLoadout, loadoutGroup, and loadout prototypes for job/species gear. Use when changing what a job or species spawns with. Open #683 IPC role_loadouts are not master."
type: knowledge
lifecycle: active
---

# Loadouts

The preference graph is three prototype layers: `roleLoadout` → `loadoutGroup` → `loadout`. Selected player data is `RoleLoadout` (not a mob component). Clothing gear helpers also exist on `Content.Shared/Clothing/LoadoutSystem.cs`. IPC modules are **not** clothing loadout groups (`ss14-ipc-borg-modules`).

## Timeless rules

1. Validate selections with `EnsureValid` / `IsValid` before spawn equip.
2. Keep hidden jobs on `startingGear` when `setPreference: false`; do not invent editor loadouts for `editorHidden` departments unless shown in preferences.
3. Use Fish id prefixes for new Fish loadout prototypes; do not edit vanilla groups for Fish-only gear.
4. **Open `#683`**: ERT/NukeOps IPC **role_loadout** prototypes / sealed battery are not master. Confirm file existence before citing. Basic Sec/Med IPC HUD grants on master (`FishIpcJobModuleSystem`) are a different story — draft skill `ss14-fish-ipc-role-modules`.
5. `RoleLoadout.Points` is not IPC battery charge.

## How to re-verify

| Piece | Path / search |
| --- | --- |
| Role → groups | `Content.Shared/Preferences/Loadouts/RoleLoadoutPrototype.cs` |
| Selected data | `RoleLoadout.cs`, `Loadout.cs` |
| Groups / options | `LoadoutGroupPrototype.cs`, `LoadoutPrototype.cs` |
| Effects | `Content.Shared/Preferences/Loadouts/Effects/` — species/sex/job/points/group |
| Equip helpers | `Content.Shared/Clothing/LoadoutSystem.cs` |
| Sunrise / sponsor | `Content.Shared/_Sunrise/Loadouts/`, `Content.Server/_Sunrise/SponsorLoadout/` |
| Fish PDA test | `Content.IntegrationTests/Tests/_Fish/Loadouts/` |
| IPC module host (≠ clothing) | `FishIpcModuleHost` / `ss14-ipc-borg-modules` |
| Open `#683` types | `rg FishIpcRoleModuleLoadout\|role_loadouts Content.Shared Content.Server Resources` on `master` |
| Master job HUD grants | `Content.Server/_Fish/Ipc/FishIpcJobModuleSystem.cs` |

## Public API (shape — re-read signatures)

```csharp
public RoleLoadout Clone()
public void EnsureValid(HumanoidCharacterProfile profile, ICommonSession session, IDependencyCollection collection, string[] sponsorPrototypes)
public void SetDefault(/* ... */)
public bool IsValid(/* ... */, out FormattedMessage? reason)
public bool AddLoadout(ProtoId<LoadoutGroupPrototype> selectedGroup, ProtoId<LoadoutPrototype> selectedLoadout, IPrototypeManager protoManager)
public bool RemoveLoadout(/* ... */)
```

## MUST

1. Validate with `EnsureValid` / `IsValid`.
2. Keep Fish gear on Fish prototypes / startingGear as appropriate.
3. Distinguish clothing loadouts from IPC module inserts.

## MUST NOT

1. Describing `#683` IPC role-module loadouts / sealed battery as master.
2. Spawning a module via `startingGear` and also inserting into `FishIpcModuleHost` (duplicate reject).
3. Mixing sponsor Sunrise paths into required Fish job gear without reading those systems.

## Related skills

- `ss14-fish-ipc-role-modules` — OPEN PR `#683` draft
- `ss14-preferences` — profiles / spawn
- `ss14-ipc-borg-modules` — module host + job HUD grants
- `ss14-clothing` — inventory equip
- `ss14-species` — species loadout effects
- `ss14-yaml-prototypes` — prototype ids
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — open PR claims

## Antipatterns

- Pointing a Fish `roleLoadout` at a vanilla `loadoutGroup` and editing that vanilla group.
- Raising IPC `maxModules` here — that belongs on the module host / tests.
