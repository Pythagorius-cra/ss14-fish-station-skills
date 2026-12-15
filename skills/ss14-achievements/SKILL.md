---
name: ss14-achievements
description: "Fish achievement prototypes, server progress, and the fish_achievement_progress table. Use when an achievement trigger or the achievement window changes."
type: knowledge
lifecycle: active
---

# Achievements

Shared prototypes and events are under `Content.Shared/_Fish/Achievements/`: `AchievementPrototype.cs`, `AchievementCategoryPrototype.cs`, `AchievementConditionKeys.cs`, `AchievementConditionParams.cs`, `AchievementNetEvents.cs`, `AchievementAntiAbuse.cs`, `AchievementAntiAbuseLogic.cs`, `AchievementCatalogStats.cs`. Condition events include `FishSurgeryStepCompleteEvent`, `FishCritSuccumbEvent`, `FishTilePriedEvent`, and `FishAiLawChangedEvent` in `Content.Shared/_Fish/Achievements/Events/`.

The server system is `Content.Server/_Fish/Achievements/AchievementSystem.cs`. Persistence is `ss14-databases-migrations`: table `fish_achievement_progress`, methods `GetFishAchievementsAsync`, `UpsertFishAchievementProgressAsync`, and `DeleteFishAchievementsAsync`.

CVars in `FishCVars.cs`:

- `fish.achievements.min_overall_playtime_minutes` = `60`. Below that, progress is not written.
- `fish.achievements.persist_only_on_unlock` = `true`. Partial progress stays in RAM.
- `fish.achievements.max_db_upserts_per_round` = `15`. `0` disables the cap.

The client window is `Content.Client/_Fish/Achievements/AchievementWindow.cs` with `AchievementUIController` and `AchievementClientSystem`. Cards are `Content.Client/_Fish/Achievements/UI/FishAchievementCard.cs`. CRT styling comes from `ss14-ui-hud`, not from the achievement system.

`Content.IntegrationTests/Tests/_Fish/AchievementTriggerAuditTests.cs` audits triggers. Add a condition key to `AchievementConditionKeys` and to that audit in the same change.

PR #389 added the catalog. Later UI work is PR #682 and fork PR #7, which are open. Do not describe a redesigned window as master unless `AchievementWindow.cs` on master already contains it. Read the file before copying a screenshot description into a skill.

## Related skills

- `ss14-databases-migrations` — Sqlite/Postgres pair, fish_achievement_progress
- `ss14-cvars-system` — FishCVars including fish.casing_despawn_seconds
- `ss14-admin` — admin flags, aghost CVars

## Antipatterns

- Upserting partial progress while `persist_only_on_unlock` is true.
- Storing an `EntityUid` in `AchievementId`. The column is a string, max 128, and it is the prototype id.
- Granting an achievement from the client `AchievementClientSystem`. The server system writes the row.
- A new condition event that nothing raises. `FishSurgeryStepCompleteEvent` only counts if surgery code raises it.
