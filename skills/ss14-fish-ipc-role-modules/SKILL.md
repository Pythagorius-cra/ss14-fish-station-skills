---
name: ss14-fish-ipc-role-modules
description: "DRAFT for open PR #683 — ERT/NukeOps IPC role module loadouts and sealed Syndicate battery. EmpScreen module and basic job HUD grants may exist on master; sealed battery / role_loadouts do not. Use only on that PR branch."
type: knowledge
lifecycle: draft
---

# IPC role modules / sealed battery — **DRAFT / UNMERGED** (`#683`)

> **STATUS: OPEN PR — NOT ON `master` for sealed battery + ERT/NukeOps role loadout prototypes.**  
> Re-check: `gh pr view 683 --repo makura-games/fish-station --json state,mergedAt`  
> and `rg FishIpcSealedBattery|FishIpcRoleModuleLoadout|role_loadouts Content.Shared Content.Server Resources` on your checkout.

Do **not** describe `FishIpcSealedBatteryComponent` or ERT/NukeOps **role_loadout** auto-grants as master behavior until that PR merges.

## What may already be on master (do not conflate)

Re-verify each bullet on `master`:

| Already plausible on master | Where to look |
| --- | --- |
| IPC host `maxModules` + insert rules | `Resources/Prototypes/_Fish/Ipc/ipc.yml`, `SharedFishIpcModuleSystem.CanInsertModule` — `ss14-ipc-borg-modules` / `#694` shape |
| Module prototypes including EmpScreen | `Resources/Prototypes/_Fish/Ipc/Modules/modules.yml` — id `FishIpcModuleEmpScreen` |
| Omnitool tool hand | `FishIpcModuleToolHand` → `toolPrototype` |
| **Basic job HUD grants** (e.g. Sec/Med department → vision HUD) | `Content.Server/_Fish/Ipc/FishIpcJobModuleSystem.cs` on master — this is **not** the `#683` sealed-battery / antag loadout story |

`#683` adds data-driven **role loadout prototypes**, antag/profile Fish bits, and **sealed battery** so ERT/NukeOps IPC kits and non-swappable cells can ship without hard-coding more departments into the job system. EmpScreen **module** existing ≠ EmpScreen **role grant** from this PR.

## How to re-verify (PR branch)

| Piece | Path / search |
| --- | --- |
| Role loadout prototype type | `Content.Shared/_Fish/Ipc/FishIpcRoleModuleLoadoutPrototype.cs` |
| Job / grant system touches | `Content.Server/_Fish/Ipc/FishIpcJobModuleSystem.cs` (diff vs master) |
| Sealed battery | `Content.Shared/_Fish/Ipc/FishIpcSealedBatteryComponent.cs` |
| Antag / humanoid Fish bits | `AntagLoadProfileRuleComponent.Fish.cs`, `AntagSpecifierPrototype.Fish.cs`, `RandomHumanoidSettingsPrototype.Fish.cs` |
| YAML | `Resources/Prototypes/_Fish/Ipc/Modules/role_loadouts.yml` + antag/roundstart touches |
| Locales | `Resources/Locale/**/_strings/_fish/ipc/` |
| Tests | `FishIpcConnectedTest`, `FishIpcMechanicsTest` under IntegrationTests |

## Mental model (PR)

```
Role / antag spawn as IPC
  → loadout prototype / job system selects modules
  → inserts via CanInsertModule (cap, whitelist, exclusion still apply)
  → optional sealed battery players should not freely swap
```

## Timeless rules (on `#683` work, and after merge if still true)

1. Keep grants **data-driven** (YAML + prototype type), not a growing switch of hard-coded antag ids in C# when a loadout file can express them.
2. Update en-US and ru-RU together.
3. Extend integration tests for the grant path and sealed battery rules.
4. Say in the PR body what already exists on master (module prototypes / basic HUD grants) vs what this PR adds (role loadouts / sealed battery).
5. Never bypass `CanInsertModule` for role grants.
6. Do not confuse borg `BorgModuleComponent` hands with IPC modules (`ss14-interaction-system`).

## MUST NOT

1. Document sealed battery or ERT/NukeOps role_loadouts as shipped on master while the PR is open.
2. Claim “there are no IPC auto-grants on master” — basic job HUD grants may already exist; be precise.
3. Bypass insert rules to force a kit that violates cap or exclusion groups.

## After merge (checklist)

- [ ] Flip `lifecycle` to `active` only after merge.
- [ ] Update `ss14-anti-hallucination` / `ss14-pr-workflow` open-PR rows.
- [ ] Distinguish clearly in related skills: job HUD grants vs role_loadouts vs sealed battery.
- [ ] Re-run EmpScreen / ERT / NukeOps spawn tests named in the PR.

## Related skills

- `ss14-ipc-borg-modules` — FishIpcModuleHost vs BorgModule
- `ss14-loadouts-system` — roleLoadout; #683 IPC grants not merged
- `ss14-game-rules` — GameTicker, antag selection
- `ss14-emp` — SharedEmpSystem, FishIpcModuleEmpScreen
- `ss14-anti-hallucination` — known false claims agents must not invent
- `ss14-skill-router` — symptom → skill entry map
- `ss14-bugfix-patterns` — merged fix shapes
- `ss14-pr-workflow` — master PRs, CI names, changelog, auto-draft label
- `ss14-pythagorius-workflow` — PR body shape, Can* gates, CodeRabbit templates
