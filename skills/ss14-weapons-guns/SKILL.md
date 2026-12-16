---
name: ss14-weapons-guns
description: "SharedGunSystem spent ammo, ejection, revolver caseless delete, and execution shots. Use when a gun, cartridge, or casing changes."
type: knowledge
lifecycle: active
---

# Guns and casings

`Content.Shared/Weapons/Ranged/Systems/SharedGunSystem.cs` is the shared gun. Fish hooks are marked blocks (`Fish-start` / `Fish-end`), not a fork gun class.

## Timeless rules

1. **Every path that marks ammo spent must raise `SpentAmmoChangedEvent`** (including execution, which historically bypasses `SetCartridgeSpent`).
2. **Server owns deletes and despawn arming.** Caseless `DeleteOnSpawn` → clear slot, `Del` only when `_net.IsServer`. Spent casing `TimedDespawn` only when **not** contained.
3. **Do not treat YAML `TimedDespawn` alone as the Fish spent-casing design** — owner is `SpentCasingSystem`.
4. **Do not invent a second spent-ammo event type** beside the existing Fish events (`SpentAmmoChangedEvent`, `SpentCasingEjectedEvent`).
5. Pickup of spent ammo is cancelled with `PopupEntity` (not obsolete popup wrappers).

## How to re-verify

| Topic | Path / search |
| --- | --- |
| Mark spent + Dirty | `SetCartridgeSpent` in `SharedGunSystem.cs` |
| Eject + sound + event | `EjectCartridge` — `PlayPvs`, `SpentCasingEjectedEvent` |
| Caseless delete | `SharedGunSystem.Revolver` — `DeleteOnSpawn` |
| Fish casing system | `Content.Shared/_Fish/Weapons/Casings/` — `MarkSpent`, `TryArmDespawn` |
| Execution raise | `Content.Server/_Sunrise/Execution/ExecutionSystem.cs` — `SpentAmmoChangedEvent` |
| CVar | `fish.casing_despawn_seconds` in `FishCVars.cs` |
| Tests | `Content.IntegrationTests/Tests/_Fish/Weapons/SpentCasingTest.cs` |

## SharedGunSystem hooks

`SetCartridgeSpent` writes `Spent`, dirties that field, sets appearance, raises `SpentAmmoChangedEvent`, and may toggle trash tags when `MarkSpentAsTrash` is set. `SpentCasingSystem` listens.

`EjectCartridge` detaches onto the grid, may `TryThrow`, plays eject sound via `Audio.PlayPvs`, raises `SpentCasingEjectedEvent`. Do not add a second unguarded eject sound.

Caseless path: search `DeleteOnSpawn` in the revolver partial. Comment intent: caseless must not stay in the cylinder. `MarkSpent` returns before `AddComp` when `DeleteOnSpawn` is true.

## Execution

Execution sets `Spent` / appearance itself for cartridge and hitscan cartridge comps, then raises `SpentAmmoChangedEvent` because it does not call `SetCartridgeSpent`. A new spent-ammo subscriber must keep working for that raise. Using namespace historically `Content.Shared._Fish.Weapons.Casings`.

## Timer / pause

See `ss14-bugfix-patterns` for `SpentAt`, `[AutoPausedField]`, and container arming. CVar details: `ss14-cvars-system`. Eject uses throwing/audio skills. Pause-safe review reply templates: `ss14-pr-workflow`. Live rounds ejected by pump/revolver stay; tests name those contracts — extend them rather than inventing parallel suites.

## MUST

1. Raise `SpentAmmoChangedEvent` from every spent path.
2. Arm despawn only outside containers; keep caseless on the server `Del` path.
3. Gate new casing tests with `WaitPost` mutations and `WaitAssertion` checks (`ss14-fish-tests-authoring`).

## MUST NOT

1. Treat YAML `TimedDespawn` alone as the Fish design.
2. Delete caseless ammo on the client.
3. Invent a second spent-ammo event type.

## Related skills


- `ss14-skill-evals` — scenarios to verify an agent picked the right skill
- `ss14-anti-hallucination` — known false claims agents must not invent
- `ss14-skill-router` — symptom → skill entry map
- `ss14-bugfix-patterns` — merged fix shapes
- `ss14-throwing` — TryThrow and casing eject
- `ss14-projectiles` — ProjectileShotEvent, bluespace artillery tests
- `ss14-combat-damage` — TryChangeDamage, DisarmedEvent
- `ss14-cvars-system` — FishCVars including fish.casing_despawn_seconds
- `ss14-announcements-system` — PlayPvs / PlayPredicted / PlayGlobal
- `ss14-fish-tests-authoring` — WaitPost / WaitAssertion, Fish integration tests
- `ss14-fish-ecs-systems` — server authority for deletes / despawn

## Decision procedure when touching spent ammo

1. Find every writer of `Spent` / spent visuals (`rg SpentAmmoChangedEvent` / `SetCartridgeSpent` / execution).
2. Ensure each writer raises the event subscribers already listen to — or migrate all writers through one helper.
3. Decide container vs world: timer arms only when loose; caseless never becomes a spent casing entity.
4. Pause: lifetime fields that must survive admin pause follow `[AutoPausedField]` + current pause subtraction (`ss14-bugfix-patterns`).
5. Tests: one method per contract; mutations in `WaitPost`, asserts in `WaitAssertion`.

## Antipatterns

- Deleting caseless ammo on the client.
- Arming `TimedDespawnComponent` inside the magazine.
- Forgetting the execution raise when moving spent logic onto `SetCartridgeSpent` only.
- Playing a second eject sound next to `EjectCartridge`.
- Documenting exact `Within(...)` tolerances from an old review as eternal law — re-derive from tick rate + formula.
