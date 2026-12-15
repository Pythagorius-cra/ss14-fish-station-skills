---
name: ss14-game-rules
description: "GameTicker, antag selection, and Fish game-rule tests. Use when a roundstart rule, antag, or preset changes."
type: knowledge
lifecycle: active
---

# Game rules

`GameTicker` owns the round loop and game-rule add/start/end APIs. Individual modes are `GameRuleSystem<T>` subclasses under `Content.Server/GameTicking/Rules/`. A Fish rule should be its own system that subscribes to ticker events, not a new branch inside `GameTicker.cs`, unless the change is a one-line hook with `Fish-start` / `Fish-end`.

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Server/GameTicking/GameTicker.cs` | Round loop |
| `Content.Server/GameTicking/GameTicker.GameRule.cs` | Add/start/end rules |
| `Content.Server/GameTicking/Rules/GameRuleSystem.cs` | Rule base |
| `Content.Server/GameTicking/Rules/GameRuleSystem.Utility.cs` | Utilities |
| `Content.Server/Antag/AntagSelectionSystem.API.Assignment.cs` | Antag assignment |
| `Content.Server/GameTicking/Rules/AntagLoadProfileRuleSystem.cs` | Profile load rule |
| `Content.Shared/_Fish/Antag/SharedFishAntagRulesSystem.cs` | Fish antag rules |
| `Content.Server/_Fish/PlanetWar/` | Planet war rule systems |
| `Content.Server/_Sunrise/BloodCult/GameRule/BloodCultRuleSystem.cs` | Blood cult |
| `Content.Server/_Fish/DmArena/DmArenaMatchSystem.cs` | DM arena |
| `Content.IntegrationTests/Tests/_Fish/GameRules/` | Fish rule tests |
| Sunrise GameTicker partials (`PresetEligibility`, `ServerJoinPipeline`, `RoundEndMusic`) | Sunrise hooks |

## Public API

From `GameTicker` game-rule partial:

```csharp
public EntityUid AddGameRule(string ruleId)
public EntityUid? AddFilteredGameRule(EntProtoId gameRule)
public bool IsIgnored(EntProtoId gameRule)
public bool StartGameRule(string ruleId)
public bool StartGameRule(string ruleId, out EntityUid ruleEntity)
public bool StartGameRule(EntityUid ruleEntity, GameRuleComponent? ruleData = null)
public bool EndGameRule(EntityUid ruleEntity, GameRuleComponent? ruleData = null)
public bool IsGameRuleAdded<T>() / IsGameRuleAdded(EntityUid) / IsGameRuleAdded(string) / whitelist overloads
public bool IsGameRuleActive<T>() / IsGameRuleActive(EntityUid) / IsGameRuleActive(string) / whitelist overloads
public void ClearGameRules()
public IEnumerable<EntityUid> GetAddedGameRules()
public IEnumerable<Entity<T>> GetAddedGameRules<T>() where T : Component
public IEnumerable<EntityUid> GetActiveGameRules()
public IEnumerable<Entity<T>> GetActiveGameRules<T>() where T : Component
public IEnumerable<EntityPrototype> GetAllGameRulePrototypes()
```

`DummyGameRule` constant = `"DummyNonAntag"`.

## Fish-specific notes

- `Content.Server/_Fish/GameTicking/Rules/Components/AntagLoadProfileRuleComponent.Fish.cs` appears on open PR `#683`'s file list — **confirm it is on master before editing**. Do not claim `#681`/`#683` as merged.
- Planet war: `PlanetWarRuleComponent`, `PlanetWarGuideSystem`, `PlanetWarBriefingSystem`, `PlanetWarVulpkaninRuleSystem` + client guide — a rule, not a species prototype.
- Blood cult Fish work: PRs `#368` / `#489`. Cult cuffs: `Resources/Prototypes/_Sunrise/BloodCult/Entities/Items/cuff.yml` with `breakoutTime: 15`.
- DM arena: `DmArenaMatchSystem` + kit EUI; tests `DmArenaMatchTests`, `DmArenaStoreTests`.
- Nuke-ops / zombies rules: `ss14-nuke`, `ss14-zombies`.

## MUST

1. Add/start/end rules through `GameTicker` public methods.
2. Put Fish mode logic in dedicated rule systems under `_Fish`.
3. Use `SharedFishAntagRulesSystem` / antag prototypes for antag bans — not `ExcludeFromRandomSpecies`.

## MUST NOT

1. Starting FTL or a blackout from a rule by copying `ObrNadzorSystem` internals — call that system's public API (`ss14-obr-nadzor`).
2. Marking a rule test `Dirty = false` when it changes `GameTicker` run level.
3. Claiming open `#683` Fish antag profile files as present on master without checking.

## Related skills

- `ss14-mind` — antag minds / objectives
- `ss14-ghost-roles` — role spawners / takeover
- `ss14-nuke` — nuke-ops + bomb
- `ss14-blood-cult` — BloodCultRuleSystem
- `ss14-zombies` — ZombieRuleSystem
- `ss14-obr-nadzor` — call public methods from rules
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — open PR claims
- `ss14-bugfix-patterns` — merged fix shapes

## Antipatterns

- Lobby tests without `Dirty = true`, `DummyTicker = false`, and `InLobby = true` when required.
- Using `ExcludeFromRandomSpecies` to ban an antag.
- Embedding CentComm shuttle calls inside `GameTicker.cs` instead of the owning system.
