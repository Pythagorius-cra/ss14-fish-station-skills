---
name: ss14-mind
description: "SharedMindSystem minds, objectives, and visiting. Use when a player body, ghost visit, or objective is attached."
type: knowledge
lifecycle: active
---

# Minds

`Content.Shared/Mind/SharedMindSystem.cs`:

- `GetMind` / `TryGetMind` by `NetUserId` or by entity `MindContainerComponent`
- `IsCharacterDeadPhysically`, `IsCharacterUnrevivablePhysically`
- `UnVisit`, `WipeMind` (session or mind uid)
- `TryAddObjective`, `AddObjective`, `TryRemoveObjective`
- `SetExamineInfo`

Ghost role transfer uses `GhostRoleSystem.GhostRoleInternalCreateMindAndTransfer` and then the mind APIs. `ForceMakeGhostRoleSystem` does not replace `WipeMind`.

Objectives added with `TryAddObjective` take a prototype id string. Animal objectives are a Fish layer on top: `Content.Server/_Fish/Objectives/Systems/AnimalObjectivesSystem.cs`, `AnimalObjectivesRuleSystem.cs`, `AnimalObjectiveTrackerSystem.cs`, and `AnimalObjectiveConditionsSystem.cs`. The changelog text says rodents get goals such as eat, drink, look around, and leave on the shuttle. Those conditions live in the Fish objective systems, not in `TryAddObjective` itself.

`Content.Shared/Mind/SharedMindSystem.Relay.cs` is the relay partial. Examine text is `SetExamineInfo` plus `Content.Shared/Mind/MindExamineSystem.cs`.

## Related skills

- `ss14-game-rules` — GameTicker, antag selection
- `ss14-ghost-roles` — GhostRoleSystem, forceghostrole
- `ss14-cloning` — CloningSystem and mind transfer
- `ss14-pai` — PAISystem, SyndicatePaiSystem

## Antipatterns

- Storing the player's entity uid as the mind id. `TryGetMind` is keyed by `NetUserId` for the session and by `MindContainerComponent` for the body.
- Adding objectives on the client.
- Wiping the mind on ghosting. `UnVisit` ends a visit. `WipeMind` clears the character.
