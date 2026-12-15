---
name: ss14-blood-cult
description: "Sunrise blood cult rules and the Fish cult pass from PRs #368 and #489. Use when a cult rune, structure, or cult item changes."
type: knowledge
lifecycle: active
---

# Blood cult

Sunrise blood cult round logic is `BloodCultRuleSystem`. Runes/actions live under Sunrise BloodCult runes systems. Fish cult work landed as PRs `#368` and `#489`. Cult cuffs use `breakoutTime: 15` in Sunrise cult cuff YAML — not the default `60f` (`ss14-doafter-system`, `ss14-bugfix-patterns`).

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Server/_Sunrise/BloodCult/GameRule/BloodCultRuleSystem.cs` | Rule API |
| `Content.Server/_Sunrise/BloodCult/Runes/Systems/BloodCultSystem.cs` | Runes root |
| `BloodCultSystem.Actions.cs` / `BloodCultSystem.Rune.cs` | Actions / runes |
| Structures under `_Sunrise/BloodCult/Structures/` | Runic door/girder/craft |
| Objectives under `_Sunrise/BloodCult/Objectives/` | Kill targets |
| `Resources/Prototypes/_Sunrise/BloodCult/Entities/Items/cuff.yml` | Cult cuffs `breakoutTime: 15` |

## Public API

From `BloodCultRuleSystem`:

```csharp
public void AddCultTarget(BloodCultRuleComponent rule)
public bool AddSpecificCultTarget(EntityUid target, BloodCultRuleComponent rule)
public bool RemoveSpecificCultTarget(EntityUid target, BloodCultRuleComponent rule)
public BloodCultRuleComponent? GetRule()
public void ChangeSacrificeCount(BloodCultRuleComponent rule, int count)
public bool CultAwakened()
public bool TargetsKill()
public bool MakeCultist(EntityUid cultist, BloodCultRuleComponent rule, bool assignMindData = true, bool giveStartingItems = false)
```

## Fish-specific notes

Start/stop the mode through `GameTicker` APIs (`ss14-game-rules`). Mind assignment uses `ss14-mind`. Do not mix blood cult with revolutionary systems. Prefer `PopupEntity` for cult feedback.

## MUST

1. Use rule APIs: `MakeCultist`, target add/remove, `CultAwakened`, `TargetsKill`, `ChangeSacrificeCount`.
2. Keep cult cuff `breakoutTime: 15` when editing that prototype.
3. Put rune/structure behavior in Sunrise BloodCult systems, not ad-hoc GameTicker branches.

## MUST NOT

1. Applying default 60s breakout assumptions to cult cuffs.
2. Editing cult rule from the client.
3. Hardcoding sacrifice counts instead of `ChangeSacrificeCount`.

## Related skills

- `ss14-game-rules` — ticker add/start/end
- `ss14-mind` — cultist minds / objectives
- `ss14-doafter-system` — cuff breakout timing
- `ss14-bugfix-patterns` — cuff-related merged fixes
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — breakout time myths

## Notes for agents

- Cult structures (runic doors/girders) are Sunrise structure systems, not vanilla `DoorSystem` forks.
- Objectives use cult objective systems under Sunrise BloodCult Objectives.
- Cross-link `ss14-game-rules` for ticker start/end of the cult rule.

## Antipatterns

- Mixing blood cult with revolutionary systems.
- Spawning cultists without `MakeCultist`.
