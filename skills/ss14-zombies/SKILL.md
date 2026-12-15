---
name: ss14-zombies
description: "SharedZombieSystem and the Sunrise zombie action partial. Use when infection or a zombie action changes."
type: knowledge
lifecycle: active
---

# Zombies

`Content.Shared/Zombies/SharedZombieSystem.cs` is the shared infection and zombie logic. Sunrise actions are `Content.Shared/_Sunrise/Zombies/SharedZombieSystem.Actions.cs`. The partial keeps the zombie namespace. A Fish change uses `Fish-start` / `Fish-end` inside that file or a new partial under `_Fish` that keeps the original namespace, the same way `SharedBorgSystem.HandOffer.cs` does.

Zombie damage uses `DamageableSystem`. Infection should not cancel unrelated do-afters except through `interruptsDoAfters` on the damage it deals.

Turning a player into a zombie is not `PolymorphSystem` unless the zombie system calls it. Kitsune is not a zombie. Do not share the transform timer.

`ExcludeFromRandomSpecies` does not block zombie infection. It blocks random species rolls.

## Related skills

- `ss14-game-rules` — GameTicker, antag selection
- `ss14-medical` — health analyzer, IPC welding heal
- `ss14-mind` — SharedMindSystem, objectives
- `ss14-status-effects` — StatusEffectsSystem / StatusEffectNew

## Antipatterns

- Wiping the mind on infection if the zombie is still the same player. `WipeMind` ends the character.
- Adding a zombie action with `AddAction` and never `RemoveAction` when the cure runs.
- Routing infection through `FishIpcModuleInsertAttemptEvent`. IPC modules are boards. An IPC can still be damaged. Read `SharedZombieSystem` before special-casing the chassis.
