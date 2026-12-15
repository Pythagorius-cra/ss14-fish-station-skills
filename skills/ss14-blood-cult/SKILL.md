---
name: ss14-blood-cult
description: "Sunrise blood cult rules and the Fish cult pass from PRs #368 and #489. Use when a cult rune, structure, or cult item changes."
type: knowledge
lifecycle: active
---

# Blood cult

The rule is `Content.Server/_Sunrise/BloodCult/GameRule/BloodCultRuleSystem.cs` with `BloodCultRuleComponent.cs`. Actions are `Content.Server/_Sunrise/BloodCult/Runes/Systems/BloodCultSystem.Actions.cs`. Cultists use `BloodCultistRoleComponent`. Structures include `Content.Server/_Sunrise/BloodCult/Structures/RunicDoorSystem.cs`.

Fish changes landed in PR #368 and the follow-up fix PR #489. They did not move the cult into `Content.Server/_Fish`. A new Fish-only cult item still gets a `Fish` id if it is a new prototype. Edits inside the Sunrise cult files use `Fish-start` / `Fish-end` only when the hunk is Fish-specific. A Sunrise file that Fish maintains in place often already uses Sunrise markers. Do not stack both marker styles on one line. The prefix rule says not to mix markers from different forks in one task. If you are changing Fish behavior inside a Sunrise cult file, the active fork is Fish, so the marker is `Fish-start`. If you are fixing Sunrise cult behavior for every fork, that change does not belong in a Fish-only skills change.

Cult cuffs in `Resources/Prototypes/_Sunrise/BloodCult/Entities/Items/cuff.yml` set `breakoutTime: 15`. They do not inherit the `60f` component default. `HandcuffBreakoutTime_DefaultIsSixtySeconds` spawns the default component, not these cuffs.

PR #582 (flesh cult heart throwing combat mode) was closed without merge. Flesh cult tests that do exist are `Content.IntegrationTests/Tests/_Fish/FleshCult/FleshCultTests.cs`. Read that test before describing heart behavior.

## Related skills

- `ss14-game-rules` — GameTicker, antag selection
- `ss14-mind` — SharedMindSystem, objectives
- `ss14-doafter-system` — TryStartDoAfter, Cancel, cuff breakout id

## Antipatterns

- Setting cult cuff `breakoutTime` back to 60 because the component default changed. The YAML value is intentional.
- Calling `ObrNadzorSystem` from a cult rune. Different console.
- Adding a cult objective with `TryAddObjective` and a prototype that is not in the cult rule's list. The rule system decides which objectives exist.
