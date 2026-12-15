---
name: ss14-projectiles
description: "SharedProjectileSystem and the shot event SharedGunSystem raises. Use when a bullet, hitscan cartridge, or shooter id changes."
type: knowledge
lifecycle: active
---

# Projectiles

`SharedProjectileSystem` owns projectile embed/hit/shooter helpers. `SharedGunSystem` spawns shots, sets `ProjectileComponent.Weapon`, calls `SetShooter`, and raises `ProjectileShotEvent`. Hitscan cartridges are different — they may never spawn a `ProjectileComponent`.

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Projectiles/SharedProjectileSystem.cs` | Projectile sim |
| `Content.Shared/_Starlight/Weapon/SharedProjectileSystem.Starlight.cs` | Starlight partial |
| `Content.Shared/Weapons/Ranged/Systems/SharedGunSystem.cs` | Shot spawn path |
| Hitscan / cartridge comps | `HitScanCartridgeAmmoComponent` |
| `Content.Server/_Fish/Artillery/BluespaceArtillerySystem.cs` | Fish artillery ≠ guns |
| `Content.Server/_Sunrise/BluespaceArtillery/BluespaceArtilleryDesignatorSystem.cs` | Designator |
| `Content.Shared/_Sunrise/BluespaceArtillery/BluespaceArtilleryDesignatorComponent.cs` | Designator data |

## Public API

From `SharedProjectileSystem`:

```csharp
public void EmbedDetach(EntityUid uid, EmbeddableProjectileComponent? component, EntityUid? user = null)
public void DetachAllEmbedded(Entity<EmbeddedContainerComponent> container)
public void SetShooter(EntityUid id, ProjectileComponent component, EntityUid shooterId)
```

Events: `ProjectileReflectAttemptEvent`, `ProjectileHitEvent`, `BeforeProjectileHitEvent`, `ProjectileShotEvent` (raised by gun system on the projectile).

Gun path after spawn: `EnsureComp<ProjectileComponent>`, set `Weapon` to gun uid, `SetShooter` to user (or gun if no user), `SetWorldRotation`, raise `ProjectileShotEvent`, `Physics.SetLinearVelocity` so the projectile keeps shooter velocity.

## Fish-specific notes

PR #655 changed bluespace artillery timing/laser scale — tests `FishBluespaceArtilleryDesignatorTimingTest`, `FishBluespaceArtilleryConsolePresetsTest`. Artillery is **not** `SharedGunSystem`. Spent casings: `SpentCasingSystem` subscribes to cartridge types; caseless client `Del` is gated with `_netManager.IsServer` (`ss14-weapons-guns`, `ss14-netcode-system`).

## MUST

1. Set shooter with `SetShooter`; prefer user over gun when user is non-null.
2. Raise `ProjectileShotEvent` only for actual projectile entities.
3. Keep hitscan / artillery on their own systems.

## MUST NOT

1. Raising `ProjectileShotEvent` for a hitscan that never spawned a projectile.
2. Setting shooter to the gun when user is non-null.
3. Predicting `Del` of projectiles/casings on the client when server already gates deletion.

## Related skills

- `ss14-weapons-guns` — spent ammo / eject / execution
- `ss14-physics-system` — velocity / collide
- `ss14-explosions` — explosive projectiles
- `ss14-combat-damage` — hit damage
- `ss14-tests-authoring` — Fish artillery tests
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent projectile APIs

## Notes for agents

- Hitscan cartridges still raise spent events without always spawning `ProjectileComponent`.
- Artillery timing tests are Fish-specific — do not “fix” them inside `SharedGunSystem`.
- Cross-link `ss14-weapons-guns` for spent/eject ownership.

## Antipatterns

- Re-setting linear velocity in `ProjectileShotEvent` unless intentionally replacing the gun vector.
- Treating bluespace artillery as `SharedGunSystem`.
