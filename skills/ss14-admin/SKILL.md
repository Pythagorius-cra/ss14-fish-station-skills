---
name: ss14-admin
description: "Admin commands, ghost roles, and Fish aghost interaction flags. Use when an admin verb, command, or aghost default changes."
type: knowledge
lifecycle: active
---

# Admin tools

Commands implement `IConsoleCommand` or a localized command base. They must not take `[Dependency] EntityQuery<T>`. Admin player list/erase APIs live on `AdminSystem`. Ghost-role forcing is `forceghostrole` (`ss14-ghost-roles`). Performance Guardian admin command is `PgAdminCommand` (`ss14-performance-guardian` / `ss14-cvars-system`).

## Timeless rules

1. **Admin-only commands need the correct `AdminFlags`.** Do not `Del` typed uids without a flag.
2. **Commands inject systems**, never `[Dependency] EntityQuery<T>` — that injection is EntitySystem-only (`ss14-fish-ecs-systems`).
3. **FishCVars (`fish.*`) vs FishCCVars (`pg.*`)** — Performance Guardian is `pg.*`, not `fish.pg_*`.
4. **Aghost restriction defaults are CVars**, not commands; do not unrestrict production on loopback by default.
5. **Admin logs are English** + `ToPrettyString`. EORG popup CVars are not admin chat announcements — use `SendAdminAnnouncement` for the admin channel.

## How to re-verify

| Topic | Path / search |
| --- | --- |
| Player list / erase | `Content.Server/Administration/Systems/AdminSystem.cs` |
| Deferred bans / deadmin | `Content.Server/_Fish/Administration/Managers/` |
| forceghostrole | `Content.Server/_Fish/GhostRoles/ForceMakeGhostRoleCommand.cs` |
| Aghost / EORG CVars | `FishCVars.cs` — `fish.aghost_`, `fish.eorg_popup_` |
| PG CVars | `FishCCVars` — `pg.` (`ss14-cvars-system`) |
| Admin announce | `IChatManager.SendAdminAnnouncement` |

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Server/Administration/Systems/AdminSystem.cs` | Player list, erase |
| `Content.Server/_Fish/Administration/Managers/BanManager.Deferred.cs` | Fish deferred bans |
| `Content.Server/_Fish/Administration/Managers/AdminManager.Deadmin.cs` | Deadmin |
| `Content.Server/_Fish/GhostRoles/ForceMakeGhostRoleCommand.cs` | `forceghostrole` |
| `Content.IntegrationTests/Tests/_Fish/Administration/DeadminReconnectTest.cs` | Deadmin reconnect |
| `Content.IntegrationTests/Tests/_Fish/Ghost/AdminGhostTests.cs` | Aghost tests |
| `Content.Client/_Fish/RoundEnd/NoEorgPopup.xaml` | EORG popup UI |
| Fish CVars under `Content.Shared/_Fish` | aghost + EORG + `FishCCVars` pg.* |

## Public API

From `AdminSystem`:

```csharp
public void UpdatePlayerList(ICommonSession player)
public PlayerInfo? GetCachedPlayerInfo(NetUserId? netUserId)
public void Erase(NetUserId uid) // nested erase path raises EraseEvent
```

`EraseEvent` is `record struct EraseEvent(NetUserId PlayerNetUserId)`.

`ForceMakeGhostRoleCommand` uses `[Dependency] private ForceMakeGhostRoleSystem _forceMake` and `[AdminCommand(AdminFlags.Admin)]`. Command string: `forceghostrole`. `HTNSystem` checks `AdminFlags.Debug` before accepting `RequestHTNMessage`.

## Fish-specific notes

Aghost defaults are CVars, not commands:

- `fish.aghost_default_interaction_restricted` default `true`, `SERVERONLY | ARCHIVE`
- `fish.aghost_unrestrict_on_localhost` default `false`, same flags

The localhost flag comment warns a reverse proxy often looks like loopback — default stays restricted; local servers enable the exception in `development.toml`.

EORG popup: `fish.eorg_popup_message`, `fish.eorg_popup_link` (replicated), `fish.eorg_popup_time` default `5f`. That popup is not an admin announcement — use `SendAdminAnnouncement` for admin-only channel.

Performance Guardian CVars are `FishCCVars` with names `pg.*` (e.g. `pg.enabled`), **not** `fish.pg_*`.

## MUST

1. Flag admin-only commands with the correct `AdminFlags`.
2. Inject systems (`ForceMakeGhostRoleSystem`), never `EntityQuery<T>`, in commands.
3. Keep aghost restriction defaults; only opt into localhost unrestrict via CVar/config.

## MUST NOT

1. Unrestricting aghost on `127.0.0.1` by default in production configs.
2. Logging admin actions in Russian — cuff interrupt style logs are English + `ToPrettyString`.
3. Treating EORG popup CVars as admin chat announcements.

## Related skills


- `ss14-ghost-roles` — `forceghostrole`, raffles
- `ss14-achievements` — admin-facing achievement tools
- `ss14-performance-guardian` — Pg admin window / classifier
- `ss14-cvars-system` — FishCVars + `FishCCVars` `pg.*`
- `ss14-mind` — erase/mind interactions
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — CVar naming (`pg.*`)
- `ss14-bugfix-patterns` — admin-related merged fixes

## Antipatterns

- A command that `Del`s whatever uid the player types without an admin flag.
- Naming PG CVars `fish.pg_*` — upstream uses `pg.*` on `FishCCVars`.
- Using obsolete `PopupClient` in admin tools; prefer `PopupEntity`.
