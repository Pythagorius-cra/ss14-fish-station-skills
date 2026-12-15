---
name: ss14-fish-ipc-role-modules
description: "DRAFT for open PR #683 — ERT/NukeOps IPC role module loadouts and sealed Syndicate battery. EmpScreen module prototype may already exist on master; auto-grants do not. Use only on that PR branch."
type: knowledge
lifecycle: draft
---

# IPC role modules / sealed battery (OPEN PR `#683`)

**Status:** open. Do **not** describe role auto-grants or `FishIpcSealedBatteryComponent` as master behavior.

What **is** on master today: IPC host `maxModules: 4`, module prototypes including `FishIpcModuleEmpScreen`, omnitool tool hand — see `ss14-ipc-borg-modules` and `#694`.

## Source of truth (PR paths)

| Piece | Path |
| --- | --- |
| Role loadout prototype type | `Content.Shared/_Fish/Ipc/FishIpcRoleModuleLoadoutPrototype.cs` |
| Job module system | `Content.Server/_Fish/Ipc/FishIpcJobModuleSystem.cs` |
| Sealed battery | `Content.Shared/_Fish/Ipc/FishIpcSealedBatteryComponent.cs` |
| Antag profile Fish bits | `Content.Server/_Fish/GameTicking/Rules/Components/AntagLoadProfileRuleComponent.Fish.cs`, `AntagSpecifierPrototype.Fish.cs`, `RandomHumanoidSettingsPrototype.Fish.cs` |
| YAML | `Resources/Prototypes/_Fish/Ipc/Modules/role_loadouts.yml` plus antag/roundstart touches |
| Locales | `Resources/Locale/en-US/_strings/_fish/ipc/ipc.ftl`, `ru-RU` |
| Tests touched | `FishIpcConnectedTest`, `FishIpcMechanicsTest` |

## Mental model

```
Role / antag spawn as IPC
  → FishIpcJobModuleSystem reads role_loadouts
  → inserts modules up to host rules (CanInsertModule still applies)
  → optional sealed battery that players should not freely swap
```

`CanInsertModule` / exclusion groups / whitelist from master still apply. Role loadouts must not smash the cap or duplicate exclusion groups.

## MUST (on `#683` work)

1. Keep grants data-driven in `role_loadouts.yml` + prototype type.
2. Update en-US and ru-RU together.
3. Extend integration tests for the grant path and sealed battery rules.
4. Say in the PR body that EmpScreen **module** may already exist — this PR is the **grant/battery** story.

## MUST NOT

1. Document sealed battery or ERT auto-modules as shipped on master.
2. Bypass `CanInsertModule` for role grants.
3. Confuse borg `BorgModuleComponent` hands with IPC modules (`ss14-interaction-system`).

## Related skills

- `ss14-ipc-borg-modules` — FishIpcModuleHost maxModules:4 vs BorgModule
- `ss14-loadouts-system` — roleLoadout; #683 IPC grants not merged
- `ss14-game-rules` — GameTicker, antag selection
- `ss14-emp` — SharedEmpSystem, FishIpcModuleEmpScreen
- `ss14-anti-hallucination` — known false claims agents must not invent
- `ss14-skill-router` — symptom → skill entry map
- `ss14-bugfix-patterns` — merged #687/#686/#654/#694 fix shapes
- `ss14-pr-workflow` — master PRs, CI names, changelog, auto-draft label
