---
name: ss14-projectiles
description: "SharedProjectileSystem and the shot event SharedGunSystem raises. Use when a bullet, hitscan cartridge, or shooter id changes."
type: knowledge
lifecycle: active
---

# Projectiles

`Content.Shared/Projectiles/SharedProjectileSystem.cs` is the projectile sim. Starlight adds `Content.Shared/_Starlight/Weapon/SharedProjectileSystem.Starlight.cs`.

`SharedGunSystem` after it spawns a shot:

- `EnsureComp<ProjectileComponent>`
- sets `Weapon` to the gun uid
- `Projectiles.SetShooter` to the user or, if there is no user, the gun
- `TransformSystem.SetWorldRotation`
- raises `ProjectileShotEvent` as a local event on the projectile

Hitscan cartridges are `HitScanCartridgeAmmoComponent`. They still raise `SpentAmmoChangedEvent` from `SetCartridgeSpent` or from `ExecutionSystem`. They do not all spawn a `ProjectileComponent`. `SpentCasingSystem` subscribes to both cartridge types.

`Content.Shared/Weapons/Ranged/Systems/SharedGunSystem.cs` also calls `Physics.SetLinearVelocity` so the projectile keeps the shooter's velocity. Do not set velocity again in `ProjectileShotEvent` unless you are replacing that vector on purpose.

PR #655 changed bluespace artillery timing and laser scale. The designator component is `Content.Shared/_Sunrise/BluespaceArtillery/BluespaceArtilleryDesignatorComponent.cs`. The test is `FishBluespaceArtilleryDesignatorTimingTest`. The console presets test is `FishBluespaceArtilleryConsolePresetsTest`. Artillery is not `SharedGunSystem`. It has `Content.Server/_Fish/Artillery/BluespaceArtillerySystem.cs` and `Content.Server/_Sunrise/BluespaceArtillery/BluespaceArtilleryDesignatorSystem.cs`.

## Related skills

- `ss14-weapons-guns` — SetCartridgeSpent, eject, execution raise
- `ss14-physics-system` — PreventCollideEvent, shoves, throwing
- `ss14-explosions` — QueueExplosion
- `ss14-tests-authoring` — WaitPost / WaitAssertion, Fish integration tests

## Antipatterns

- Raising `ProjectileShotEvent` for a hitscan that never spawned a projectile.
- Setting the shooter to the gun when the user is non-null. The gun code uses the user first.
- Predicting `Del` of the projectile on the client. Casing deletion of caseless ammo is already gated with `_netManager.IsServer`.
