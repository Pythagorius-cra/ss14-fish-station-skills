---
name: ss14-achievements
description: "Fish achievement prototypes, server progress, and the fish_achievement_progress table. Use when an achievement trigger or the achievement window changes."
type: knowledge
lifecycle: active
---

# Achievements

Fish achievements are a fork feature: shared prototypes/events under `Content.Shared/_Fish/Achievements/`, server `AchievementSystem` (+ condition partials), DB table `fish_achievement_progress`, and a client window. Progress is server-authoritative.

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/_Fish/Achievements/AchievementPrototype.cs` | Achievement proto |
| `AchievementCategoryPrototype.cs` / `AchievementConditionKeys.cs` / `AchievementConditionParams.cs` | Catalog keys |
| `AchievementNetEvents.cs` / `AchievementAntiAbuse*.cs` / `AchievementCatalogStats.cs` | Net + anti-abuse |
| `Content.Shared/_Fish/Achievements/Events/` | Condition events (surgery, succumb, tile pry, AI law, …) |
| `Content.Server/_Fish/Achievements/AchievementSystem.cs` | Unlock / progress |
| `AchievementConditionSystem*.cs` | Condition partials |
| `AchievementPlaytimeSystem.cs` / `AchievementBanCleanupSystem.cs` | Playtime / ban cleanup |
| `Content.Client/_Fish/Achievements/AchievementWindow.cs` | Client window |
| `AchievementUIController` / `AchievementClientSystem` / `UI/FishAchievementCard.cs` | UI |
| DB migrations (`ss14-databases-migrations`) | `fish_achievement_progress` |

## Public API

From `AchievementSystem`:

```csharp
public void SendSnapshot(ICommonSession session)
public Task<bool> TryUnlockAsync(ICommonSession session, string achievementId)
public Task<bool> TryAddProgressAsync(ICommonSession session, string achievementId, int delta = 1)
```

Persistence methods (preferences/DB layer): `GetFishAchievementsAsync`, `UpsertFishAchievementProgressAsync`, `DeleteFishAchievementsAsync`.

CVars in `FishCVars.cs`:

- `fish.achievements.min_overall_playtime_minutes` = `60` — below that, progress is not written
- `fish.achievements.persist_only_on_unlock` = `true` — partial progress stays in RAM
- `fish.achievements.max_db_upserts_per_round` = `15` (`0` disables the cap)

## Fish-specific notes

`AchievementTriggerAuditTests` audits triggers — add a condition key to `AchievementConditionKeys` and to that audit in the same change. PR #389 added the catalog. Later UI work (PR #682 / fork PR #7) may be open — **do not** describe a redesigned window as master unless `AchievementWindow.cs` on master already contains it. CRT styling comes from `ss14-ui-hud`, not the achievement system.

## MUST

1. Unlock/progress only through server `TryUnlockAsync` / `TryAddProgressAsync`.
2. Raise condition events from gameplay code (e.g. surgery must raise `FishSurgeryStepCompleteEvent`).
3. Keep AchievementId as the prototype string (max 128), not an `EntityUid`.

## MUST NOT

1. Upserting partial progress while `persist_only_on_unlock` is true.
2. Granting achievements from `AchievementClientSystem`.
3. Claiming open UI redesign PRs as merged.

## Related skills

- `ss14-databases-migrations` — Sqlite/Postgres pair, `fish_achievement_progress`
- `ss14-cvars-system` — FishCVars
- `ss14-admin` — admin flags
- `ss14-ui-hud` — CRT / window chrome
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — open PR claims

## Antipatterns

- A new condition event that nothing raises.
- Storing EntityUid in the achievement id column.
- Bypassing the playtime gate CVar in custom grant paths.
