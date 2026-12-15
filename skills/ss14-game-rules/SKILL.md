---
name: ss14-game-rules
description: "GameTicker, antag selection, and Fish game-rule tests. Use when a roundstart rule, antag, or preset changes."
type: knowledge
lifecycle: active
---

# Game rules

`Content.Server/GameTicking/GameTicker.cs` is the round loop. Sunrise partials include `GameTicker.Sunrise.PresetEligibility.cs`, `GameTicker.Sunrise.ServerJoinPipeline.cs`, and `GameTicker.Sunrise.RoundEndMusic.cs`. A Fish rule should be its own system that subscribes to ticker events, not a new branch inside `GameTicker.cs`, unless the change is a one-line hook with `Fish-start` / `Fish-end`.

Antag assignment: `Content.Server/Antag/AntagSelectionSystem.API.Assignment.cs` and `Content.Server/GameTicking/Rules/AntagLoadProfileRuleSystem.cs`. Fish data on those flows:

- `Content.Shared/_Fish/Antag/SharedFishAntagRulesSystem.cs`
- `Content.Server/_Fish/GameTicking/Rules/Components/AntagLoadProfileRuleComponent.Fish.cs` is part of open PR #683's file list. Confirm it is on master before editing it. The antag rules system file above is on master.

Tests: `Content.IntegrationTests/Tests/_Fish/GameRules/AntagPrototypeRulesTest.cs` and `DynamicRuleLowPopTests.cs`.

Planet war is `Content.Server/_Fish/PlanetWar/` (`PlanetWarRuleComponent`, `PlanetWarGuideSystem`, `PlanetWarBriefingSystem`, `PlanetWarVulpkaninRuleSystem`). The client guide is `Content.Client/_Fish/PlanetWar/PlanetWarGuideSystem.cs`. It is a rule, not a species prototype.

Blood cult is `Content.Server/_Sunrise/BloodCult/GameRule/BloodCultRuleSystem.cs`. Fish work on it landed as PRs #368 and #489. Cult cuffs are `Resources/Prototypes/_Sunrise/BloodCult/Entities/Items/cuff.yml` with `breakoutTime: 15`.

DM arena is `Content.Server/_Fish/DmArena/DmArenaMatchSystem.cs` and the kit EUI. Tests: `DmArenaMatchTests`, `DmArenaStoreTests`.

## Related skills

- `ss14-mind` — SharedMindSystem, objectives
- `ss14-ghost-roles` — GhostRoleSystem, forceghostrole
- `ss14-nuke` — NukeSystem
- `ss14-blood-cult` — BloodCultRuleSystem
- `ss14-zombies` — SharedZombieSystem

## Antipatterns

- Starting FTL or a blackout from the rule system by copying `ObrNadzorSystem`. Call the public method on that system.
- Marking a rule test `Dirty = false` when it changes `GameTicker` run level. Lobby tests in the pool skill set `Dirty = true`, `DummyTicker = false`, and `InLobby = true`.
- Using `ExcludeFromRandomSpecies` to ban an antag. That flag is the random-species spawn. Antag bans belong on the antag prototype and `SharedFishAntagRulesSystem`.
