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

## Related skills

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
