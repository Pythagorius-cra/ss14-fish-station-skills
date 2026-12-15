---
name: ss14-admin
description: "Admin commands, ghost roles, and Fish aghost interaction flags. Use when an admin verb, command, or aghost default changes."
type: knowledge
lifecycle: active
---

# Admin tools

Commands implement `IConsoleCommand` or a localized command base. They must not take `[Dependency] EntityQuery<T>`. `ForceMakeGhostRoleCommand` uses `[Dependency] private ForceMakeGhostRoleSystem _forceMake` and `[AdminCommand(AdminFlags.Admin)]`. The command string is `forceghostrole`.

`PgAdminCommand` is the Performance Guardian command. `HTNSystem` checks `AdminFlags.Debug` before it accepts `RequestHTNMessage`.

Aghost defaults are CVars, not commands:

- `fish.aghost_default_interaction_restricted` default `true`, `SERVERONLY | ARCHIVE`
- `fish.aghost_unrestrict_on_localhost` default `false`, same flags

The comment on the localhost flag says a reverse proxy often looks like loopback, so the default stays restricted. Local servers enable the exception in `development.toml`.

`Content.Server/_Fish/Administration/` contains `BanManager.Deferred.cs` and `AdminManager.Deadmin.cs`. The reconnect test is `Content.IntegrationTests/Tests/_Fish/Administration/DeadminReconnectTest.cs`. Ghost admin tests are `Content.IntegrationTests/Tests/_Fish/Ghost/AdminGhostTests.cs`.

EORG popup text is `fish.eorg_popup_message` and `fish.eorg_popup_link`, replicated, with `fish.eorg_popup_time` default `5f`. The client widget is `Content.Client/_Fish/RoundEnd/NoEorgPopup.xaml`. That popup is not an admin announcement. `SendAdminAnnouncement` is the admin-only channel.

## Related skills

- `ss14-achievements` — prototypes, CVars, AchievementSystem
- `ss14-performance-guardian` — PgLoadClassifier, admin window
- `ss14-cvars-system` — FishCVars including fish.casing_despawn_seconds
- `ss14-mind` — SharedMindSystem, objectives

## Antipatterns

- A command that calls `Del` on whatever uid the player types without the admin flag. `ForceMakeGhostRoleCommand` is already flagged.
- Unrestricting aghost on `127.0.0.1` by default. The CVar comment explains why that is wrong in production.
- Logging admin actions in Russian. The cuff interrupt log is English and uses `ToPrettyString`.
