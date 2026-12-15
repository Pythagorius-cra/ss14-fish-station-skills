---
name: ss14-ghost-roles
description: "GhostRoleSystem raffles and the Fish forceghostrole command. Use when a ghost role, spawner, or take-over rules change."
type: knowledge
lifecycle: active
---

# Ghost roles

`GhostRoleSystem` is the server registry for ghost roles, raffles, EUIs, and takeover. Fish adds force-make-role admin tools and Fish rule partials. Mind transfer after takeover follows `ss14-mind`.

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Server/Ghost/Roles/GhostRoleSystem.cs` | Register, raffle, takeover |
| Shared ghost role messages under `Content.Shared/Ghost/Roles/` | EUI messages, raffle settings |
| `Content.Server/_Fish/Ghost/GhostRoleSystem.FishRules.cs` | Fish registration rules |
| `Content.Server/_Fish/GhostRoles/ForceMakeGhostRoleCommand.cs` | `forceghostrole` |
| ForceMakeGhostRole system/verbs in same Fish folder | Admin attach role to uid |
| `GhostRoleProfileSpawnerSystem` (Fish folder) | Profile-aware spawner |

## Public API

From `GhostRoleSystem`:

```csharp
public void OpenEui(ICommonSession session)
public void OpenMakeGhostRoleEui(ICommonSession session, EntityUid uid)
public void CloseEui(ICommonSession session)
public void CloseMakeGhostRoleEui(ICommonSession session)
public void UpdateAllEui()
public void RegisterGhostRole(Entity<GhostRoleComponent> role)
public void UnregisterGhostRole(Entity<GhostRoleComponent> role)
public void LeaveRaffle(ICommonSession player, uint identifier)
public void LeaveAllRaffles(ICommonSession player)
public void Request(ICommonSession player, uint identifier)
public bool Takeover(ICommonSession player, uint identifier)
public void Follow(ICommonSession player, uint identifier)
public void GhostRoleInternalCreateMindAndTransfer(ICommonSession player, EntityUid roleUid, EntityUid mob, GhostRoleComponent? role = null)
public int GetGhostRoleCount()
public GhostRoleInfo[] GetGhostRolesInfo(ICommonSession? player)
public void Reset(RoundRestartCleanupEvent ev)
public void SetMode(EntityUid uid, GhostRolePrototype prototype, string verbText, GhostRoleMobSpawnerComponent? component, EntityUid? userUid = null)
public void OnGhostRoleRadioMessage(Entity<GhostRoleMobSpawnerComponent> entity, ref GhostRoleRadioMessage args)
```

`Takeover` is `bool` and takes the session plus a raffle identifier. Do not spawn the mob in the EUI — call `Takeover` or `GhostRoleInternalCreateMindAndTransfer`.

## Fish-specific notes

PR #309 added `forceghostrole`. Requires `AdminFlags.Admin`. Usage from the command comment:

```
forceghostrole <uid> <name> <description> [rules]
forceghostrole <uid> <name> <description> <raffle proto|initial extend max> [rules]
```

`args.Length` must be from 3 to 7. System: `ForceMakeGhostRoleSystem`. Verbs: `ForceMakeGhostRoleVerbSystem`. This attaches a role to an existing entity uid; it does not replace `RegisterGhostRole` for prototype roles. PAI empty devices still use these APIs (`ss14-pai`).

## MUST

1. Register/unregister roles through `RegisterGhostRole` / `UnregisterGhostRole`.
2. Complete takeover on the server via `Takeover` / `GhostRoleInternalCreateMindAndTransfer`.
3. Pair `OpenMakeGhostRoleEui` with `CloseMakeGhostRoleEui`; call `Reset` on round restart paths tests rely on.

## MUST NOT

1. Taking over from the client by raising a local event only.
2. Using `forceghostrole` from gameplay code — it is an admin command; gameplay uses `GhostRoleComponent`.
3. Leaving make-role EUIs open across round restarts.

## Related skills

- `ss14-mind` — mind create/transfer
- `ss14-game-rules` — antag/rule spawners
- `ss14-pai` — PAISystem / Syndicate PAI
- `ss14-admin` — admin flags / commands
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent takeover APIs

## Antipatterns

- Taking over a role from the client by raising a local event only.
- Forgetting `Reset` when a test starts a second round in one pair (`Dirty = true` still needs `CleanReturnAsync`).
- Spawning the mob in the EUI instead of `Takeover`.
