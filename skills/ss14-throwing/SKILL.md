---
name: ss14-throwing
description: "ThrowingSystem.TryThrow, gun ejection, and Sunrise throw modifiers. Use when a thrown item or casing eject changes."
type: knowledge
lifecycle: active
---

# Throwing

`Content.Shared/Throwing/ThrowingSystem.cs` is the throw. Sunrise modifiers are `Content.Shared/_Sunrise/Throwing/ThrowingSystem.Modifiers.cs`.

`SharedGunSystem.EjectCartridge` calls `ThrowingSystem.TryThrow(entity, ejectAngle.ToVec().Normalized() / 100, 5f)` after `AttachToGridOrMap`. The angle is offset by `3.7f` radians when the caller passed an angle. That is the casing eject. Do not add a second throw in `SpentCasingEjectedEvent`. The event is for the despawn timer.

A thrown item that is a spent casing still cannot be picked up. `GettingPickedUpAttemptEvent` cancels pickup. The throw does not clear `Spent`.

PR #582, the flesh-cult heart leaving combat mode when thrown, was closed without merge. Do not cite it as current heart behavior. `FleshCultTests` is the test file that is on master.

## Related skills

- `ss14-weapons-guns` — SetCartridgeSpent, eject, execution raise
- `ss14-physics-system` — PreventCollideEvent, shoves, throwing
- `ss14-bugfix-patterns` — merged #687/#686/#654/#694 fix shapes

## Antipatterns

- Setting `LinearVelocity` on a thrown item and also calling `TryThrow`.
- Throwing a `VirtualItemComponent`. `CanHandOff` rejects it. A throw that deletes virtual items belongs in the virtual item system, which already deletes on drop.
- Using the casing speed `5f` for a player throw. That number is the eject.
