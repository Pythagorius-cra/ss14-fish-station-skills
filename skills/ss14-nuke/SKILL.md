---
name: ss14-nuke
description: "NukeSystem and nuke-ops rule data. Use when the nuclear operative gamemode or the nuke itself changes."
type: knowledge
lifecycle: active
---

# Nuke

Station nuke arming/disarming is server `NukeSystem`. Codes often come from paper / disk flows — see `ss14-paper`. Nuke-ops round logic is separate: `NukeopsRuleSystem` under game rules, not the bomb entity system.

## Timeless rules

1. Arm/disarm/activate through `NukeSystem` public methods — not client prediction as authority.
2. Generate codes with `GenerateRandomNumberString` for consistency with paper/disk.
3. Drive round win/lose via `NukeopsRuleSystem` + nuke events, not ad-hoc `QueueExplosion` alone.
4. `ActivateBomb` queues explosion then deletes the entity — callers must expect that.
5. Do not hardcode the live round code into prototypes as player-facing text.

## How to re-verify

| Piece | Path / search |
| --- | --- |
| Bomb API | `Content.Server/Nuke/NukeSystem.cs` — `ArmBomb`, `DisarmBomb`, `ToggleBomb`, `ActivateBomb`, `SetRemainingTime` |
| Component | `Content.Server/Nuke/NukeComponent.cs` |
| Code paper / label | `NukeCodePaperSystem.cs`, `NukeLabelSystem.cs` |
| Shared types / disk / UI | `Content.Shared/Nuke/` |
| Nuke-ops rule | `Content.Server/GameTicking/Rules/NukeopsRuleSystem.cs` + `NukeopsRuleComponent` |
| Operative / role comps | `Content.Shared/NukeOps/`, `Content.Shared/Roles/Components/NukeopsRoleComponent.cs` |
| Sunrise telecrystal/uplink partials | `Content.Server/_Sunrise/GameTicking/Rules/NukeopsRuleSystem.Sunrise*.cs` |
| Events | `rg NukeExplodedEvent\|NukeDisarmSuccessEvent\|SunriseNukeArmedEvent Content` |

## Source of truth

| Path | Role |
| --- | --- |
| `NukeSystem.cs` | Arm / disarm / activate / timer / code gen |
| `NukeComponent.cs` | Bomb entity state |
| `NukeCodePaperSystem.cs` / `NukeLabelSystem.cs` | Paper/label code surfaces |
| `Content.Shared/Nuke/` | Shared messages / disk types |
| `NukeopsRuleSystem.cs` | Round win/lose / ops rule |
| Explosion path | `ss14-explosions` after `ActivateBomb` |

## Public API (shape — re-read signatures)

```csharp
public string GenerateRandomNumberString(int length)
public void ArmBomb(EntityUid uid, NukeComponent? component = null)
public void DisarmBomb(EntityUid uid, NukeComponent? component = null)
public void ToggleBomb(EntityUid uid, NukeComponent? component = null)
public void ActivateBomb(EntityUid uid, NukeComponent? component = null, TransformComponent? transform = null)
public void SetRemainingTime(EntityUid uid, float timer, NukeComponent? component = null)
```

## Procedures

1. **Code** — `GenerateRandomNumberString`; push onto paper/disk via paper systems (`ss14-paper`).
2. **Arm / disarm** — `ArmBomb` / `DisarmBomb` / `ToggleBomb` on the server; BUI only sends messages.
3. **Detonate** — `ActivateBomb` queues explosion then deletes the entity — callers must not assume the uid survives.
4. **Timer** — `SetRemainingTime` rather than writing timer fields by hand.
5. **Round outcome** — listen to nuke events from `NukeopsRuleSystem`; do not `QueueExplosion` as a fake win condition.

## MUST

1. Use bomb APIs for arm/disarm/activate.
2. Consistent code generation with paper/disk.
3. Separate bomb entity concerns from nuke-ops rule concerns.

## MUST NOT

1. Hardcoding the nuke code in a prototype as the live round code.
2. Arming from client-only BUI without server handlers.
3. Calling `ActivateBomb` from a rule without understanding entity deletion.

## Related skills


- `ss14-game-rules` — nuke-ops rule
- `ss14-paper` — code paper / disk text
- `ss14-explosions` — explosion intensity
- `ss14-shuttles` — nuke-ops shuttle components
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent arm APIs

## Antipatterns

- Bypassing disk/paper code checks.
- Editing only `NukeopsRuleComponent` when the bug is in `ArmBomb` announcement path.
