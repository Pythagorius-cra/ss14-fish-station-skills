---
name: ss14-projectiles
description: "SharedProjectileSystem and the shot event SharedGunSystem raises. Use when a bullet, hitscan cartridge, or shooter id changes."
type: knowledge
lifecycle: active
---

# Projectiles

`SharedProjectileSystem` owns projectile embed/hit/shooter helpers. `SharedGunSystem` spawns shots, sets `ProjectileComponent.Weapon`, calls `SetShooter`, and raises `ProjectileShotEvent`. Hitscan cartridges are different — they may never spawn a `ProjectileComponent`.

## Timeless rules

1. Set shooter with `SetShooter`; prefer user over gun when user is non-null.
2. Raise `ProjectileShotEvent` only for actual projectile entities — not hitscan that never spawned one.
3. Keep hitscan / artillery on their own systems — bluespace artillery is not `SharedGunSystem`.
4. Gate client `Del` of projectiles/casings with server authority patterns (`ss14-weapons-guns`, `ss14-netcode-system`).
5. Prefer `PopupEntity` for player-facing fails.

## How to re-verify

| Piece | Path / search |
| --- | --- |
| Projectile sim | `Content.Shared/Projectiles/SharedProjectileSystem.cs` — `SetShooter`, `EmbedDetach`, `DetachAllEmbedded` |
| Starlight partial | `Content.Shared/_Starlight/Weapon/SharedProjectileSystem.Starlight.cs` |
| Gun shot path | `Content.Shared/Weapons/Ranged/Systems/SharedGunSystem.cs` — `AttemptShoot`, `Shoot`, `SetShooter`, `ProjectileShotEvent` |
| Hitscan / cartridge | `rg HitScanCartridge\|CartridgeAmmo Content.Shared/Weapons` |
| Fish artillery | `Content.Server/_Fish/Artillery/BluespaceArtillerySystem.cs` |
| Designator | `Content.Server/_Sunrise/BluespaceArtillery/`, `Content.Shared/_Sunrise/BluespaceArtillery/` |
| Events | `ProjectileHitEvent`, `BeforeProjectileHitEvent`, `ProjectileReflectAttemptEvent`, `ProjectileShotEvent` |
| Artillery tests | `rg BluespaceArtillery Content.IntegrationTests/Tests/_Fish` |

## Source of truth

| Path | Role |
| --- | --- |
| `SharedProjectileSystem.cs` | Shooter / embed / detach |
| `SharedGunSystem` shot path | Spawn, `Weapon`, `SetShooter`, `ProjectileShotEvent` |
| Hitscan cartridge systems | May never create `ProjectileComponent` |
| `BluespaceArtillerySystem` | Fish artillery ≠ gun projectiles |
| Physics velocity inherit | gun system helpers (`ss14-physics-system`) |

## Public API (shape — re-read signatures)

```csharp
public void EmbedDetach(EntityUid uid, EmbeddableProjectileComponent? component, EntityUid? user = null)
public void DetachAllEmbedded(Entity<EmbeddedContainerComponent> container)
public void SetShooter(EntityUid id, ProjectileComponent component, EntityUid shooterId)
```

Gun path after spawn (re-read current code): ensure projectile comp, set `Weapon`, `SetShooter`, raise `ProjectileShotEvent`, inherit velocity via physics helpers as the gun system does.

## Procedures

1. **Spawned projectile** — after spawn: set `Weapon`, `SetShooter(user preferred)`, raise `ProjectileShotEvent`, inherit velocity as gun system does.
2. **Hitscan** — do **not** raise `ProjectileShotEvent` when no projectile entity exists.
3. **Embed** — detach with `EmbedDetach` / `DetachAllEmbedded`; honor embed events.
4. **Artillery** — keep on Fish/Sunrise artillery systems; extend their tests (`ss14-tests-authoring`).
5. **Deletes** — server-authoritative; do not predict `Del` of projectiles/casings when server already gates deletion.

## MUST

1. `SetShooter` with correct identity.
2. `ProjectileShotEvent` only for real projectiles.
3. Separate hitscan / artillery ownership.

## MUST NOT

1. Raising `ProjectileShotEvent` for hitscan with no projectile entity.
2. Setting shooter to the gun when user is non-null.
3. Predicting `Del` of projectiles/casings when server already gates deletion.

## Related skills

- `ss14-weapons-guns` — spent ammo / eject / execution
- `ss14-physics-system` — velocity / collide
- `ss14-explosions` — explosive projectiles
- `ss14-combat-damage` — hit damage
- `ss14-tests-authoring` — Fish artillery tests
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent projectile APIs

## Antipatterns

- Re-setting linear velocity in `ProjectileShotEvent` unless intentionally replacing the gun vector.
- Treating bluespace artillery as `SharedGunSystem`.
