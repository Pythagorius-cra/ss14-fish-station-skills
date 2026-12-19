---
name: ss14-ghost-roles
description: "GhostRoleSystem raffles and the Fish forceghostrole command. Use when a ghost role, spawner, or take-over rules change."
type: knowledge
lifecycle: active
---

# Ghost roles

`GhostRoleSystem` is the server registry for ghost roles, raffles, EUIs, and takeover. Fish adds force-make-role admin tools and Fish rule partials. Mind transfer after takeover follows `ss14-mind`.

## Timeless rules

1. Register/unregister roles through `RegisterGhostRole` / `UnregisterGhostRole`.
2. Complete takeover on the server via `Takeover` / `GhostRoleInternalCreateMindAndTransfer` — do not spawn the mob in the EUI alone.
3. Admin force-make attaches a role to an existing uid; gameplay still uses `GhostRoleComponent` registration.
4. Pair make-role EUI open/close; call `Reset` on round restart paths tests rely on.
5. Prefer `PopupEntity` for player-facing role fails.

## How to re-verify

| Piece | Path / search |
| --- | --- |
| Registry / raffle / takeover | `Content.Server/Ghost/Roles/GhostRoleSystem.cs` |
| Shared messages | `Content.Shared/Ghost/Roles/` |
| Fish registration rules | `Content.Server/_Fish/Ghost/GhostRoleSystem.FishRules.cs` |
| Force-make command | `Content.Server/_Fish/GhostRoles/ForceMakeGhostRoleCommand.cs` — command `forceghostrole` |
| Force-make system / verbs | `ForceMakeGhostRoleSystem.cs`, `ForceMakeGhostRoleVerbSystem.cs` (same folder) |
| Profile-aware spawner | `Content.Server/_Fish/GhostRoles/GhostRoleProfileSpawnerSystem.cs` |
| Admin flag | `rg AdminFlags ForceMakeGhostRole` |

## Public API (shape — re-read signatures)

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
```

`forceghostrole` usage (re-read command help if args change):

```
forceghostrole <uid> <name> <description> [rules]
forceghostrole <uid> <name> <description> <raffle proto|initial extend max> [rules]
```

## MUST

1. Register/unregister through the registry APIs.
2. Complete takeover via `Takeover` / `GhostRoleInternalCreateMindAndTransfer`.
3. Pair `OpenMakeGhostRoleEui` with `CloseMakeGhostRoleEui`; `Reset` on round restart test paths.

## MUST NOT

1. Taking over from the client by raising a local event only.
2. Using `forceghostrole` from gameplay code — admin command; gameplay uses `GhostRoleComponent`.
3. Leaving make-role EUIs open across round restarts.

## Related skills


- `ss14-mind` — mind create/transfer
- `ss14-game-rules` — antag/rule spawners
- `ss14-pai` — PAISystem / Syndicate PAI
- `ss14-admin` — admin flags / commands
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent takeover APIs

## Antipatterns

- Spawning the mob in the EUI instead of `Takeover`.
- Forgetting `Reset` when a test starts a second round in one pair.
