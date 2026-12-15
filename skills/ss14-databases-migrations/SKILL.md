---
name: ss14-databases-migrations
description: "EF Core migrations for Fish Station, including the fish_achievement_progress table. Use when player data must survive restarts. Most gameplay changes do not need a migration."
type: knowledge
lifecycle: active
---

# Databases and migrations

Most Fish PRs do not touch the database. Casing lifetime, cuff time, and module caps are prototypes or CVars. Add a migration only when a row must exist after the server process exits.

## Mental model

```
ServerDbContext (+ Model.Fish.cs)
  → DbSet<FishAchievementProgress>
  → Sqlite + Postgres migration pair
  → ServerDbBase.Achievements / ServerDbManager.Achievements APIs
  → gated by fish.achievements.* CVars (not schema)
```

## Timeless rules

1. Most gameplay knobs are CVars/prototypes — add a migration only for data that must survive process exit.
2. Always ship **Sqlite + Postgres** migration pairs for the same schema change.
3. Fish tables belong under Fish/DB partials — do not bolt Fish columns onto Sunrise likes tables.
4. Persistence CVars gate writes; they are not a substitute for a missing table.

## How to re-verify

| Piece | Path / search |
| --- | --- |
| Fish model | `Content.Server.Database/_Fish/Model.Fish.cs` |
| Migration dirs | `Content.Server.Database/Migrations/Sqlite/`, `.../Postgres/` |
| Achievements APIs | `Content.Server/_Fish/Database/ServerDbBase.Achievements.cs` |
| Cue | `rg fish_achievement_progress Content.Server.Database` |

## Source of truth

| Piece | Path |
| --- | --- |
| Context / model | `Content.Server.Database` — Fish partial `Content.Server.Database/_Fish/Model.Fish.cs` |
| Sqlite migrations | `Content.Server.Database/Migrations/Sqlite/` |
| Postgres migrations | `Content.Server.Database/Migrations/Postgres/` |
| Fish achievements pair | `20260821164303_FishAchievements` (Sqlite) / `20260821164318_FishAchievements` (Postgres) → table `fish_achievement_progress` |
| Server CRUD | `Content.Server/_Fish/Database/ServerDbBase.Achievements.cs`, `ServerDbManager.Achievements.cs` |
| Shared extension point | `Content.Server/Database/ServerDbManagerExt.cs` |
| Sunrise likes (separate) | `Content.Server/_Sunrise/Database/` — do not add Fish columns there |

Re-find: `rg fish_achievement_progress Content.Server.Database` and `rg UpsertFishAchievement Content.Server/_Fish/Database`.

## Table shape (achievements)

```csharp
[Table("fish_achievement_progress")]
public sealed class FishAchievementProgress
{
    public int Id { get; set; }
    public Guid PlayerUserId { get; set; }
    public string AchievementId { get; set; }  // MaxLength 128 — prototype id
    public int Progress { get; set; }
    public DateTimeOffset? UnlockedAt { get; set; }
    public DateTimeOffset UpdatedAt { get; set; }
}
```

Unique index: `(PlayerUserId, AchievementId)`. Public helpers: `GetFishAchievementsAsync`, `UpsertFishAchievementProgressAsync`, `DeleteFishAchievementsAsync`.

## Write limits (CVars, not schema)

On `FishCVars` (re-read `Content.Shared/_Fish/CCVars/FishCVars.cs`):

- `fish.achievements.min_overall_playtime_minutes` default `60`
- `fish.achievements.persist_only_on_unlock` default `true` — partial progress stays in RAM
- `fish.achievements.max_db_upserts_per_round` default `15` (`0` = no cap)

With `persist_only_on_unlock`, a partial tick must **not** call `UpsertFishAchievementProgressAsync`. Model comment: row created when progress is written or unlock happens.

## Procedures

1. **Decide if you need a migration** — only for durable player/account data. Tunables → CVars (`ss14-cvars-system`); round state → components.
2. **Add a pair** — generate/update **both** Sqlite and Postgres migrations; never edit a shipped migration file.
3. **Keep names aligned** — `[Table("…")]` matches migration `ToTable`.
4. **Store prototype ids / Guids** — never entity `Uid` values that die with the round.
5. **Tests** — integration DB is in-memory; do not assert a Sqlite file on disk from `PoolManager` (`ss14-tests-authoring`).

## MUST

1. Ship Sqlite + Postgres together.
2. Keep `AchievementId` ≤ 128 chars (prototype id string).
3. Respect persist CVars when calling upsert.

## MUST NOT

1. A migration for a designer-tunable number.
2. Updating only one provider’s migration.
3. Storing entity uids in `fish_achievement_progress`.
4. Adding Fish columns onto Sunrise roadmap tables.

## Related skills

- `ss14-achievements` — prototypes, CVars, AchievementSystem
- `ss14-preferences` — HumanoidCharacterProfile
- `ss14-cvars-system` — FishCVars including achievements knobs
- `ss14-pr-workflow` — master PRs, CI names, changelog, auto-draft label
- `ss14-tests-authoring` — in-memory DB / PoolManager

## Antipatterns

- Editing `20260821164303_FishAchievements` after it shipped.
- Calling upsert every progress tick while `persist_only_on_unlock` is true.
- Mixing Fish achievement rows into Sunrise like/roadmap schemas.
