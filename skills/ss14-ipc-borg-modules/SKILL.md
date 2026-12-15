---
name: ss14-ipc-borg-modules
description: "Fish IPC species body, FishIpcModuleHost, and how that differs from cyborg BorgModuleComponent. Use when editing IPC modules, battery drain, or borg hand offers."
type: knowledge
lifecycle: active
---

# IPC and borg modules

These are two different containers. IPC modules are `FishIpcModule` on a species mob. Cyborg modules are `BorgModuleComponent` on a chassis. `HandOfferSystem` blocks the borg path through `IsBorgModuleContent` (`ss14-interaction-system`, `ss14-virtual-items`). It does not special-case `FishIpcModule`.

## Timeless rules

1. Cap / whitelist / duplicate / exclusion / attempt-event gates live in `CanInsertModule` — never bypass for kit grants.
2. IPC host capacity is data on the entity (`maxModules` YAML) over the component default — re-read both before changing caps; keep tests like `MaxModulesCapIsEnforced` in sync.
3. Borg module hands ≠ IPC tool hands — different components and checks.
4. Keep `Respirator` on IPC YAML (gear resolution) with asphyxiation damage/recovery zeroed + immunity — do not delete the component to “fix breathing”.
5. **Open `#683`** is sealed battery + ERT/NukeOps **role_loadouts** — not “no auto-grants exist”. Master already has basic Sec/Med HUD grants via `FishIpcJobModuleSystem`. EmpScreen **module** prototype may exist without that PR’s role grant. Draft: `ss14-fish-ipc-role-modules`.

## How to re-verify

| Piece | Path / search |
| --- | --- |
| IPC entity | `Resources/Prototypes/_Fish/Ipc/ipc.yml` — `FishIpc`, `FishIpcModuleHost`, respirator fields |
| Charge / speed / keys | `Content.Shared/_Fish/Ipc/SharedFishIpcSystem.cs` |
| Module host / insert | `Content.Shared/_Fish/Ipc/Modules/SharedFishIpcModuleSystem.cs` — `CanInsertModule`, `InstallModule` |
| Host component default | `FishIpcModuleHostComponent.cs` — `MaxModules` default vs YAML override |
| Module prototypes | `Resources/Prototypes/_Fish/Ipc/Modules/modules.yml` |
| Client IPC / modules | `Content.Client/_Fish/Ipc/` |
| Species exclude field | `Content.Shared/_Fish/Ipc/SpeciesPrototype.Fish.cs` |
| Basic job HUD grants (master) | `Content.Server/_Fish/Ipc/FishIpcJobModuleSystem.cs` |
| Borg chassis + HandOffer | `Content.Shared/Silicons/Borgs/SharedBorgSystem.cs`, `SharedBorgSystem.HandOffer.cs` — `IsBorgModuleContent` |
| Fish borg extras | `Content.Client/_Fish/Silicons/Borgs/`, `Content.Server/_Fish/BorgRest/` |
| Tests | `Content.IntegrationTests/Tests/_Fish/Ipc/`, `.../Silicons/Borgs/` |
| Open `#683` sealed battery / role_loadouts | Confirm absence on `master`: `rg FishIpcSealedBattery\|FishIpcRoleModuleLoadout\|role_loadouts` |

### Insert gate order (`CanInsertModule`) — re-read method if reordered

1. Container count `< MaxModules` else `fish-ipc-module-too-many`.
2. Whitelist else `fish-ipc-module-whitelist-deny`.
3. Same prototype not already inside else `fish-ipc-module-duplicate`.
4. `ExclusionGroup` clash else `fish-ipc-module-exclusion`.
5. `FishIpcModuleInsertAttemptEvent` not cancelled (raised on host and module).

Vision modules sharing `exclusionGroup: vision` are listed in `modules.yml` — confirm ids there, not from memory.

## MUST

1. Insert only through `CanInsertModule` / install helpers.
2. Treat borg and IPC module systems as separate.
3. Re-verify `maxModules` on the IPC entity YAML and keep cap tests aligned.

## MUST NOT

1. Calling `IsBorgModuleContent` to block an IPC omnitool.
2. Removing `Respirator` from IPC YAML.
3. Documenting `#683` sealed battery / ERT-NukeOps role_loadouts as master.
4. Claiming “there are no IPC auto-grants on master” — basic Sec/Med HUD grants may exist.

## Related skills

- `ss14-fish-ipc-role-modules` — OPEN PR `#683` draft
- `ss14-interaction-system` — `CanHandOff`
- `ss14-virtual-items` — virtual / unremoveable vs borg hands
- `ss14-species` — IPC respirator / species
- `ss14-medical` — welding heal / analyzer
- `ss14-emp` — EmpScreen module
- `ss14-loadouts-system` — clothing loadouts ≠ module host
- `ss14-bugfix-patterns` — merged fix shapes
- `ss14-power-apc` — APC adapter module ≠ `ApcComponent.MaxLoad`
- `ss14-anti-hallucination` — open PR / maxModules myths
- `ss14-skill-router` — symptom → skill map

## Antipatterns

- Raising `maxModules` in YAML without updating enforcement tests.
- Treating EmpScreen **module** existence as EmpScreen **role grant** from `#683`.
