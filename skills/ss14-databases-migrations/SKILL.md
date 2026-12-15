---
name: ss14-databases-migrations
description: "EF Core migrations for Fish Station, including the fish_achievement_progress table. Use when player data must survive restarts. Most gameplay changes do not need a migration."
type: knowledge
lifecycle: active
---

# Databases and migrations

Most Fish PRs do not touch the database. Casing lifetime, cuff time, and module caps are prototypes or CVars. Add a migration only when a row has to exist after the server process exits.

The context is `Content.Server.Database`. Providers are split:

- `Content.Server.Database/Migrations/Sqlite/`
- `Content.Server.Database/Migrations/Postgres/`

A change needs both. `20260821164303_FishAchievements` is the Sqlite migration and `20260821164318_FishAchievements` is the Postgres one. They create `fish_achievement_progress`.

The model is `Content.Server.Database/_Fish/Model.Fish.cs`. `ServerDbContext` exposes `DbSet<FishAchievementProgress>`. The unique index is `(PlayerUserId, AchievementId)`.

```csharp
[Table("fish_achievement_progress")]
public sealed class FishAchievementProgress
{
    public int Id { get; set; }
    public Guid PlayerUserId { get; set; }
    public string AchievementId { get; set; }  // MaxLength 128
    public int Progress { get; set; }
    public DateTimeOffset? UnlockedAt { get; set; }
    public DateTimeOffset UpdatedAt { get; set; }
}
```

Server methods are on `Content.Server/_Fish/Database/ServerDbBase.Achievements.cs`:

- `GetFishAchievementsAsync`
- `UpsertFishAchievementProgressAsync`
- `DeleteFishAchievementsAsync`

`Content.Server/_Fish/Database/ServerDbManager.Achievements.cs` is the manager partial. `Content.Server/Database/ServerDbManagerExt.cs` is the shared extension point. Sunrise has its own partials under `Content.Server/_Sunrise/Database/` for roadmap likes. Do not add Fish columns to a Sunrise table.

## Write limits

These are CVars, not schema:

- `fish.achievements.min_overall_playtime_minutes` default `60`
- `fish.achievements.persist_only_on_unlock` default `true` — partial progress stays in server RAM
- `fish.achievements.max_db_upserts_per_round` default `15`, and `0` means no cap

The model comment says a row is created only when progress is written or the achievement unlocks. With `persist_only_on_unlock`, a partial tick must not call `UpsertFishAchievementProgressAsync`.

## Rules

- Never edit a migration that has already shipped. Add a new pair of Sqlite and Postgres files.
- Keep the `[Table]` name and the migration `ToTable` name the same. Both say `fish_achievement_progress`.
- `AchievementId` is a prototype id string, max 128. A longer id will fail the column.
- Integration tests use an in-memory database. `ss14-tests-authoring` notes that user data is not kept between runs. Do not assert a Sqlite file on disk from `PoolManager`.

## Related skills

- `ss14-achievements` — prototypes, CVars, AchievementSystem
- `ss14-preferences` — HumanoidCharacterProfile
- `ss14-pr-workflow` — master PRs, CI names, changelog, auto-draft label

## Antipatterns

- A migration for a number designers might tune. That is `FishCVars`.
- Updating only the Sqlite migration.
- Storing entity uids in `fish_achievement_progress`. They do not survive the round. Store the prototype id.
