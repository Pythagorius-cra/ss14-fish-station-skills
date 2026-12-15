---
name: ss14-nuke
description: "NukeSystem and nuke-ops rule data. Use when the nuclear operative gamemode or the nuke itself changes."
type: knowledge
lifecycle: active
---

# Nuke

Station nuke arming/disarming is server `NukeSystem`. Codes often come from paper / disk flows — see `ss14-paper`. Nuke-ops round logic is separate: `NukeopsRuleSystem` under game rules, not the bomb entity system.

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Server/Nuke/NukeSystem.cs` | Arm, disarm, activate, timer API |
| `Content.Server/Nuke/NukeComponent.cs` | Status, intensity, disk slot, sounds |
| `Content.Server/Nuke/NukeCodePaperSystem.cs` | Code on paper |
| `Content.Server/Nuke/NukeLabelSystem.cs` | Label helpers |
| `Content.Shared/Nuke/SharedNuke.cs` | Shared nuke types |
| `Content.Shared/Nuke/NukeDiskComponent.cs` | Authentication disk |
| `Content.Shared/Nuke/NukeUiMessages.cs` | BUI messages |
| `Content.Server/GameTicking/Rules/NukeopsRuleSystem.cs` | Nuke-ops rule |
| `Content.Server/GameTicking/Rules/Components/NukeopsRuleComponent.cs` | Rule data |
| `Content.Shared/NukeOps/NukeOperativeComponent.cs` | Operative marker |
| `Content.Shared/Roles/Components/NukeopsRoleComponent.cs` | Role component |

## Public API

From `NukeSystem`:

```csharp
public string GenerateRandomNumberString(int length)
public void ArmBomb(EntityUid uid, NukeComponent? component = null)
public void DisarmBomb(EntityUid uid, NukeComponent? component = null)
public void ToggleBomb(EntityUid uid, NukeComponent? component = null)
public void ActivateBomb(EntityUid uid, NukeComponent? component = null, TransformComponent? transform = null)
public void SetRemainingTime(EntityUid uid, float timer, NukeComponent? component = null)
```

Events raised by the system:

- `NukeExplodedEvent` with `OwningStation` (`GridUid`)
- `NukeDisarmSuccessEvent`
- Sunrise storyteller: `SunriseNukeArmedEvent` on arm (nearest beacon string)

`ArmBomb` sets alert level via `AlertLevelOnActivate`, announces, plays arm music length from resolved sound, locks the disk slot, anchors if needed, sets `NukeStatus.ARMED`. `DisarmBomb` requires `ARMED`, restores deactivate alert, clamps `RemainingTime` to at least `MinimumTime`, enters `COOLDOWN`. `ActivateBomb` queues explosion then `Del(uid)`.

## Fish-specific notes

Fish does not replace `NukeSystem` with a `_Fish` partial for the bomb itself. Sunrise telecrystal/uplink partials live under `Content.Server/_Sunrise/GameTicking/Rules/NukeopsRuleSystem.Sunrise*.cs`. Do not claim open PRs as merged when documenting nuke-ops loadouts.

## MUST

1. Arm/disarm through `ArmBomb` / `DisarmBomb` / `ToggleBomb` / `ActivateBomb`.
2. Use `GenerateRandomNumberString` for code generation consistency with paper/disk.
3. Drive round win/lose via `NukeopsRuleSystem` + `NukeExplodedEvent`, not ad-hoc `QueueExplosion` only.

## MUST NOT

1. Hardcoding the nuke code in a prototype as player-facing text.
2. Arming from client prediction or client-only BUI without server handlers.
3. Calling `ActivateBomb` from a rule without understanding it deletes the entity.

## Related skills

- `ss14-game-rules` — `GameTicker.AddGameRule` / nuke-ops rule
- `ss14-paper` — code paper / disk text
- `ss14-explosions` — `QueueExplosion` intensity fields
- `ss14-shuttles` — nuke-ops shuttle components
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent arm APIs

## Antipatterns

- Bypassing disk/paper code checks.
- Forgetting `SetRemainingTime` when a rule needs a scripted timer.
- Editing only `NukeopsRuleComponent` when the bug is in `ArmBomb` announcement path.
- Using obsolete `PopupClient` for nuke UI feedback; prefer `PopupEntity`.
