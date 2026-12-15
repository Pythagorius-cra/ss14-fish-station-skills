---
name: ss14-game-rules
description: "GameTicker, antag selection, and Fish game-rule tests. Use when a roundstart rule, antag, or preset changes."
type: knowledge
lifecycle: active
---

# Game rules

`GameTicker` owns the round loop and game-rule add/start/end APIs. Individual modes are `GameRuleSystem<T>` subclasses under `Content.Server/GameTicking/Rules/`. A Fish rule should be its own system that subscribes to ticker events, not a new branch inside `GameTicker.cs`, unless the change is a one-line hook with `Fish-start` / `Fish-end`.

## Timeless rules

1. Add/start/end rules through `GameTicker` public methods — not by spawning rule entities ad-hoc.
2. Put Fish mode logic in dedicated rule systems under `_Fish` (or existing Sunrise rule systems), not growing `GameTicker.cs`.
3. Antag bans / rules use antag systems and Fish antag helpers — not `ExcludeFromRandomSpecies` as a substitute.
4. Open draft PRs (`#681`, `#683`) are **not** master rule behavior until merged — re-check before citing Fish antag profile files.
5. Integration tests that change ticker run level must stay `Dirty` appropriately (`ss14-tests-authoring`).

## How to re-verify

| Piece | Path / search |
| --- | --- |
| Round loop | `Content.Server/GameTicking/GameTicker.cs` |
| Add/start/end rules | `Content.Server/GameTicking/GameTicker.GameRule.cs` — `AddGameRule`, `StartGameRule`, `EndGameRule`, `IsIgnored` |
| Rule base | `Content.Server/GameTicking/Rules/GameRuleSystem.cs` (+ `.Utility.cs`) |
| Antag assignment | `Content.Server/Antag/AntagSelectionSystem.API.Assignment.cs` |
| Profile load rule | `Content.Server/GameTicking/Rules/AntagLoadProfileRuleSystem.cs` |
| Fish antag helpers | `Content.Shared/_Fish/Antag/SharedFishAntagRulesSystem.cs` |
| Planet war | `Content.Server/_Fish/PlanetWar/` |
| Blood cult rule | `Content.Server/_Sunrise/BloodCult/GameRule/BloodCultRuleSystem.cs` |
| DM arena | `Content.Server/_Fish/DmArena/DmArenaMatchSystem.cs` |
| Fish rule tests | `Content.IntegrationTests/Tests/_Fish/GameRules/` |
| Open `#683` Fish antag profile partials | Confirm file exists on `master` before editing — draft: `ss14-fish-ipc-role-modules` |

`DummyGameRule` constant = `"DummyNonAntag"` (re-read constant name if renamed).

## Public API (shape — re-read signatures)

```csharp
public EntityUid AddGameRule(string ruleId)
public EntityUid? AddFilteredGameRule(EntProtoId gameRule)
public bool IsIgnored(EntProtoId gameRule)
public bool StartGameRule(/* string / EntityUid overloads */)
public bool EndGameRule(EntityUid ruleEntity, GameRuleComponent? ruleData = null)
public bool IsGameRuleAdded<T>() / IsGameRuleAdded(/* uid / string / whitelist */)
public bool IsGameRuleActive<T>() / IsGameRuleActive(/* uid / string / whitelist */)
public void ClearGameRules()
public IEnumerable<EntityUid> GetAddedGameRules()
public IEnumerable<Entity<T>> GetAddedGameRules<T>() where T : Component
public IEnumerable<EntityUid> GetActiveGameRules()
public IEnumerable<Entity<T>> GetActiveGameRules<T>() where T : Component
public IEnumerable<EntityPrototype> GetAllGameRulePrototypes()
```

## Fish-specific notes

- Planet war, DM arena, blood cult, nuke-ops, zombies are separate rule systems — see Related skills.
- Cult cuff breakout times live on cuff prototypes (re-read YAML), not a magic number in this skill.
- Calling ObrNadzor from a rule: use that system's public API (`ss14-obr-nadzor`), do not copy blackout internals.

## MUST

1. Add/start/end rules through `GameTicker` public methods.
2. Put Fish mode logic in dedicated rule systems under `_Fish`.
3. Use Fish/antag prototypes for antag bans — not `ExcludeFromRandomSpecies`.

## MUST NOT

1. Starting FTL or a blackout from a rule by copying `ObrNadzorSystem` internals.
2. Marking a rule test `Dirty = false` when it changes `GameTicker` run level.
3. Claiming open `#683` Fish antag profile files as present on master without checking.

## Related skills

- `ss14-mind` — antag minds / objectives
- `ss14-ghost-roles` — role spawners / takeover
- `ss14-nuke` — nuke-ops + bomb
- `ss14-blood-cult` — BloodCultRuleSystem
- `ss14-zombies` — ZombieRuleSystem
- `ss14-obr-nadzor` — call public methods from rules
- `ss14-fish-ipc-role-modules` — OPEN `#683` draft (role loadouts / sealed battery)
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — open PR claims
- `ss14-bugfix-patterns` — merged fix shapes

## Antipatterns

- Lobby tests without `Dirty = true`, `DummyTicker = false`, and `InLobby = true` when required.
- Embedding CentComm shuttle calls inside `GameTicker.cs` instead of the owning system.
