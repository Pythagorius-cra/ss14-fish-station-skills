---
name: ss14-ghost-roles
description: "GhostRoleSystem raffles and the Fish forceghostrole command. Use when a ghost role, spawner, or take-over rules change."
type: knowledge
lifecycle: active
---

# Ghost roles

`Content.Server/Ghost/Roles/GhostRoleSystem.cs` is the registry. Methods that exist:

- `RegisterGhostRole` / `UnregisterGhostRole`
- `Request`, `Follow`, `Takeover`
- `LeaveRaffle`, `LeaveAllRaffles`
- `OpenEui`, `CloseEui`, `OpenMakeGhostRoleEui`, `CloseMakeGhostRoleEui`, `UpdateAllEui`
- `SetMode` for `GhostRoleMobSpawnerComponent`
- `GhostRoleInternalCreateMindAndTransfer`
- `Reset` on `RoundRestartCleanupEvent`

`Takeover` is `bool` and takes the session plus a raffle identifier. Do not spawn the mob in the EUI. Call `Takeover` or `GhostRoleInternalCreateMindAndTransfer`.

Fish rules on top of registration are `Content.Server/_Fish/Ghost/GhostRoleSystem.FishRules.cs`.

## Force a role by uid

PR #309 added `Content.Server/_Fish/GhostRoles/ForceMakeGhostRoleCommand.cs`. The command name is `forceghostrole`. It requires `AdminFlags.Admin`. The comment lists:

```
forceghostrole <uid> <name> <description> [rules]
forceghostrole <uid> <name> <description> <raffle proto|initial extend max> [rules]
```

`args.Length` must be from 3 to 7. The system is `ForceMakeGhostRoleSystem`. Verbs are `ForceMakeGhostRoleVerbSystem`. This does not replace `RegisterGhostRole` for prototype roles. It attaches a role to an existing entity uid.

`GhostRoleProfileSpawnerSystem` is the profile-aware spawner in the same folder.

## Related skills

- `ss14-mind` — SharedMindSystem, objectives
- `ss14-game-rules` — GameTicker, antag selection
- `ss14-pai` — PAISystem, SyndicatePaiSystem

## Antipatterns

- Taking over a role from the client by raising a local event only. `Takeover` runs on the server and checks the identifier.
- Leaving the make-role EUI open. Pair `OpenMakeGhostRoleEui` with `CloseMakeGhostRoleEui`.
- Using `forceghostrole` from gameplay code. It is an admin command. Gameplay uses `GhostRoleComponent`.
- Forgetting `Reset` when a test starts a second round in one pair. `RoundRestartCleanupEvent` is what the system already handles. Tests that set `Dirty = true` still need `CleanReturnAsync`.
