---
name: ss14-cvars-system
description: "FishCVars registration and the flags on fish.casing_despawn_seconds, achievements, CRT, and aghost. Use when adding a tunable in Content.Shared/_Fish/CCVars/FishCVars.cs."
type: knowledge
lifecycle: active
---

# CVars

Fish declarations are `[CVarDefs]` on `Content.Shared/_Fish/CCVars/FishCVars.cs` in namespace `Content.Shared.CCVar`. Read them with `IConfigurationManager`:

```csharp
[Dependency] private IConfigurationManager _cfg = default!;

var seconds = _cfg.GetCVar(FishCVars.CasingDespawnSeconds);
```

`SpentCasingSystem.MarkSpent` copies that value once onto `SpentCasingComponent.DespawnSeconds` when the component is added. Later CVar edits do not retune casings that are already spent. `0` is clamped with `Math.Max(0f, ...)` and then raised to `MinLifetimeSeconds` (`0.01f`) at arm time so the despawn still happens next tick.

## Declarations that exist

| Field | Config name | Default | Flags |
| --- | --- | --- | --- |
| `EorgPopupEnabled` | `fish.eorg_popup_enabled` | `true` | `SERVER \| REPLICATED` |
| `EorgPopupTime` | `fish.eorg_popup_time` | `5f` | `SERVER \| REPLICATED` |
| `EorgPopupMessage` | `fish.eorg_popup_message` | `""` | `SERVER \| REPLICATED` |
| `EorgPopupLink` | `fish.eorg_popup_link` | a Discord channel URL in the source | `SERVER \| REPLICATED` |
| `FishCrtThemeEnabled` | `fish.crt_theme_enabled` | `true` | `CLIENTONLY \| ARCHIVE` |
| `FishCrtEffectsEnabled` | `fish.crt_effects_enabled` | `true` | `CLIENTONLY \| ARCHIVE` |
| `AchievementsMinOverallPlaytimeMinutes` | `fish.achievements.min_overall_playtime_minutes` | `60` | `SERVERONLY` |
| `AchievementsPersistOnlyOnUnlock` | `fish.achievements.persist_only_on_unlock` | `true` | `SERVERONLY` |
| `AchievementsMaxDbUpsertsPerRound` | `fish.achievements.max_db_upserts_per_round` | `15` | `SERVERONLY` |
| `AghostDefaultInteractionRestricted` | `fish.aghost_default_interaction_restricted` | `true` | `SERVERONLY \| ARCHIVE` |
| `AghostUnrestrictOnLocalhost` | `fish.aghost_unrestrict_on_localhost` | `false` | `SERVERONLY \| ARCHIVE` |
| `CasingDespawnSeconds` | `fish.casing_despawn_seconds` | `60f` | `SERVERONLY` |

Performance Guardian CVars are a **separate** `[CVarDefs]` class, not a partial of `FishCVars`:

- `Content.Shared/_Fish/PerformanceGuardian/FishCCVars.cs` (empty shell, namespace `Content.Shared._Fish.PerformanceGuardian`)
- `FishCCVars.PerformanceGuardian.cs` — the fields

Config names use the `pg.` prefix (not `fish.pg_*`):

| Field | Config name | Default | Flags |
| --- | --- | --- | --- |
| `PgEnabled` | `pg.enabled` | `true` | `SERVERONLY \| ARCHIVE` |
| `PgSampleIntervalSeconds` | `pg.sample_interval_seconds` | `2.0f` | `SERVERONLY \| ARCHIVE` |
| `PgIncidentPressureThreshold` | `pg.incident_pressure_threshold` | `1.55f` | `SERVERONLY \| ARCHIVE` |
| `PgIncidentAtmosSpike` | `pg.incident_atmos_spike` | `2.2f` | `SERVERONLY \| ARCHIVE` |
| `PgIncidentPhysicsSpike` | `pg.incident_physics_spike` | `2.2f` | `SERVERONLY \| ARCHIVE` |
| `PgConfirmationsRequired` | `pg.confirmations_required` | `3` | `SERVERONLY \| ARCHIVE` |
| `PgWarmupSamples` | `pg.warmup_samples` | `12` | `SERVERONLY \| ARCHIVE` |
| `PgNearbyPlayerRange` | `pg.nearby_player_range` | `16f` | `SERVERONLY \| ARCHIVE` |
| `PgTopEntityLimit` | `pg.top_entity_limit` | `8` | `SERVERONLY \| ARCHIVE` |
| `PgDiagnoseBudgetMs` | `pg.diagnose_budget_ms` | `3.0f` | `SERVERONLY \| ARCHIVE` |
| `PgUiRefreshSeconds` | `pg.ui_refresh_seconds` | `2.0f` | `REPLICATED \| ARCHIVE` |

Read with `_cfg.GetCVar(FishCCVars.PgEnabled)` (correct namespace import). Do not add guardian knobs to `Content.Shared/_Fish/CCVars/FishCVars.cs`.

## Flag choice

`SERVERONLY` means the client never sees the value. Casing despawn and achievement DB limits are server-only because the client does not run `MarkSpent` and does not write `fish_achievement_progress`.

`REPLICATED` is for values the client UI reads. The EORG popup time is replicated. Do not replicate a database cap.

`CLIENTONLY | ARCHIVE` stores the CRT toggle in the client config. The server does not need it.

`ARCHIVE` on the aghost flags keeps the admin choice in the server config. `AghostUnrestrictOnLocalhost` defaults to false because a reverse proxy often presents `127.0.0.1`. The comment in `FishCVars.cs` says local development turns it on through `development.toml`.

`HandcuffComponent.BreakoutTime` is not a CVar. It is a `[DataField]` on the component, default `60f`, overridable per prototype. Do not add `fish.breakout_seconds` unless a designer asks for a live server-wide knob. Prototype overrides already exist for `Cablecuffs` (`3`), `Zipties` (`3`), and `AbductorHandcuffs` (`30`).

## Related skills

- `ss14-weapons-guns` — SetCartridgeSpent, eject, execution raise
- `ss14-bugfix-patterns` — merged #687/#686/#654/#694 fix shapes
- `ss14-achievements` — prototypes, CVars, AchievementSystem
- `ss14-admin` — admin flags, aghost CVars
- `ss14-performance-guardian` — PgLoadClassifier, admin window, `pg.*` CVars
- `ss14-anti-hallucination` — known false claims agents must not invent

## Antipatterns

- Reading `FishCVars.CasingDespawnSeconds` on the client. The flag is `SERVERONLY` and `MarkSpent` already returns unless `_net.IsServer`.
- Changing the CVar and expecting casings that already have `SpentCasingComponent` to pick up the new lifetime. The value is copied at `AddComp`.
- Putting player-facing text in a CVar and skipping FTL. `EorgPopupMessage` is an admin string, not a prototype name.
- Registering the same config name twice. `CVarDef.Create` names are global.
- Naming guardian CVars `fish.pg_*` or stuffing them into `FishCVars`. Use `FishCCVars` / `pg.*`.
