---
name: ss14-achievements
description: "Fish achievement prototypes, server progress, and the fish_achievement_progress table. Use when an achievement trigger or the achievement window changes."
type: knowledge
lifecycle: active
---

# Achievements

Fish achievements are a fork feature: shared prototypes/events under `Content.Shared/_Fish/Achievements/`, server `AchievementSystem` (+ condition partials), DB table `fish_achievement_progress`, and a client window. Progress is server-authoritative.

## Timeless rules

1. **Unlock/progress only on the server** through `TryUnlockAsync` / `TryAddProgressAsync`. Never grant from `AchievementClientSystem`.
2. **AchievementId is the prototype string** (DB max length historically 128), not an `EntityUid`.
3. **Honor write-limit CVars** (`min_overall_playtime_minutes`, `persist_only_on_unlock`, `max_db_upserts_per_round`) — do not bypass them in custom grant paths.
4. **New condition keys** must be raised from gameplay and audited with the existing trigger audit tests in the same change.
5. **Do not claim open UI redesign PRs as master** — re-read `AchievementWindow.cs` and `gh pr view` before describing shipped UI.

## How to re-verify

| Topic | Path / search |
| --- | --- |
| Unlock / progress API | `Content.Server/_Fish/Achievements/AchievementSystem.cs` |
| Condition partials | `Content.Server/_Fish/Achievements/AchievementConditionSystem*.cs` |
| Prototypes / net events | `Content.Shared/_Fish/Achievements/` |
| Client window | `Content.Client/_Fish/Achievements/AchievementWindow.cs` |
| CVars | `FishCVars.cs` — `fish.achievements.` |
| DB table / migrations | `ss14-databases-migrations` — `fish_achievement_progress` |
| Open UI work | `gh pr view 682 -R makura-games/fish-station` (**draft** while open) |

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

## Current snapshot (re-check CVars; do not treat defaults as eternal)

In `FishCVars.cs` (re-read before asserting):

- `fish.achievements.min_overall_playtime_minutes` — historically `60`
- `fish.achievements.persist_only_on_unlock` — historically `true`
- `fish.achievements.max_db_upserts_per_round` — historically `15` (`0` disables the cap)

## Fish-specific notes

`AchievementTriggerAuditTests` audits triggers — add a condition key to `AchievementConditionKeys` and to that audit in the same change. CRT styling comes from `ss14-ui-hud`, not the achievement system.

**Draft:** PR `#682` (achievements UI / skills integration) may be open. Treat redesigned-window claims as draft until merged; describe only what `AchievementWindow.cs` on master already contains.

## MUST

1. Unlock/progress only through server `TryUnlockAsync` / `TryAddProgressAsync`.
2. Raise condition events from gameplay code (e.g. surgery must raise `FishSurgeryStepCompleteEvent`).
3. Keep AchievementId as the prototype string, not an `EntityUid`.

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
