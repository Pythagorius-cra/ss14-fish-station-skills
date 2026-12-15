---
name: ss14-weapons-guns
description: "SharedGunSystem spent ammo, ejection, revolver caseless delete, and execution shots. Use when a gun, cartridge, or casing changes."
type: knowledge
lifecycle: active
---

# Guns and casings

`Content.Shared/Weapons/Ranged/Systems/SharedGunSystem.cs` is the shared gun. Fish hooks are marked blocks, not a fork gun class.

`SetCartridgeSpent` writes `CartridgeAmmoComponent.Spent`, dirties that field, sets `AmmoVisuals.Spent`, and raises `SpentAmmoChangedEvent`. If `MarkSpentAsTrash` is set it adds or removes the trash tag. `SpentCasingSystem` listens to the event.

`EjectCartridge` detaches the casing onto the grid, offsets it, calls `ThrowingSystem.TryThrow` when an angle is passed, plays `EjectSound` through `Audio.PlayPvs`, and raises `SpentCasingEjectedEvent`.

`SpentCasingSystem` ignores `DeleteOnSpawn` cartridges. Those are caseless. `SharedGunSystem.Revolver.cs` clears the cylinder slot and, on the server only, `Del`s the ammo entity:

```csharp
if (cartridge.DeleteOnSpawn)
{
    ent.Comp.AmmoSlots[index] = null;
    ent.Comp.Chambers[index] = null;
    if (_netManager.IsServer)
        Del(ammoEnt.Value);
}
```

The comment says a caseless round must not stay in the cylinder. Do not also add `SpentCasingComponent` on that entity. `MarkSpent` returns before `AddComp` when `DeleteOnSpawn` is true.

## Execution

`Content.Server/_Sunrise/Execution/ExecutionSystem.cs` sets `Spent` and appearance itself for both `CartridgeAmmoComponent` and `HitScanCartridgeAmmoComponent`, then raises `SpentAmmoChangedEvent`. It does not call `SetCartridgeSpent`. A new spent-ammo subscriber has to keep working for that raise. The using is `Content.Shared._Fish.Weapons.Casings`.

## Timer

See `ss14-bugfix-patterns` for `SpentAt`, `[AutoPausedField]`, and `fish.casing_despawn_seconds` (also `ss14-cvars-system`). Eject path uses `ss14-throwing` / `ss14-audio-system`. Pause-safe lifetime review replies: `ss14-pythagorius-workflow`. The timer component is `TimedDespawnComponent`, armed only outside a container. Live rounds that are ejected by a pump or a revolver stay. Tests: `Revolver_SpentCasingCountsFromShot_LiveEjectStays` and `Pump_SpentShellDespawnsAfterCycle_LiveShellStays`.

Pickup of spent ammo is cancelled via `GettingPickedUpAttemptEvent` with popup `fish-spent-casing-no-pickup` through `PopupEntity` (not obsolete `PopupClient`).

## MUST

1. Raise `SpentAmmoChangedEvent` from every path that marks ammo spent (including execution).
2. Arm despawn only when the casing is not contained; keep caseless `DeleteOnSpawn` on the Del path.
3. Gate new casing tests with WaitPost mutations and WaitAssertion checks (`ss14-tests-authoring`).

## MUST NOT

1. Treat YAML `TimedDespawn` alone as the Fish spent-casing design.
2. Delete caseless ammo on the client.
3. Invent a second spent-ammo event type beside the existing Fish events.

## Related skills

- `ss14-skill-evals` — scenarios to verify an agent picked the right skill
- `ss14-anti-hallucination` — known false claims agents must not invent
- `ss14-skill-router` — symptom → skill entry map
- `ss14-bugfix-patterns` — merged #687/#686/#654/#694 fix shapes
- `ss14-throwing` — TryThrow and casing eject
- `ss14-projectiles` — ProjectileShotEvent, bluespace artillery tests
- `ss14-combat-damage` — TryChangeDamage, DisarmedEvent
- `ss14-cvars-system` — FishCVars including fish.casing_despawn_seconds
- `ss14-audio-system` — PlayPvs / PlayPredicted / PlayGlobal, nadzor.ogg
- `ss14-tests-authoring` — WaitPost / WaitAssertion, Fish integration tests

## Antipatterns

- Deleting caseless ammo on the client.
- Arming `TimedDespawnComponent` inside the magazine.
- Forgetting the execution raise when you move the event onto `SetCartridgeSpent` only.
- Playing a second eject sound. `EjectCartridge` already calls `PlayPvs`.
