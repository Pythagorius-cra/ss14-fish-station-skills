---
name: ss14-explosions
description: "ExplosionSystem.QueueExplosion and the grid processing partials. Use when a bomb, grenade, or atmospheric release explodes."
type: knowledge
lifecycle: active
---

# Explosions

`Content.Server/Explosion/EntitySystems/ExplosionSystem.cs` queues work. The method on that file is:

```csharp
public void QueueExplosion(MapCoordinates epicenter, ...)
```

Processing is `ExplosionSystem.Processing.cs`. Grid traversal is `ExplosionSystem.GridMap.cs`. Sunrise RMC-specific behavior is `Content.Server/_Sunrise/Explosions/RMCExplosionSystem.cs`. A Fish grenade should call `QueueExplosion` rather than copying the tile loop.

Explosions apply damage through `DamageableSystem`. They also break tiles and can interrupt do-afters when the damage path uses the default `interruptsDoAfters: true`. A cuff breakout with `BreakOnDamage` ends if the explosion damages the cuffed player. That is the damage flag, not a special explosion subscription.

`Content.Shared/Explosion` holds the shared types. Do not spawn the visual in shared code with `PlayPvs` unless it is gated. The server queue is the authority for what tiles break.

## Related skills

- `ss14-projectiles` — ProjectileShotEvent, bluespace artillery tests
- `ss14-atmos-system` — AtmosphereSystem, vents, grid welding
- `ss14-combat-damage` — TryChangeDamage, DisarmedEvent

## Antipatterns

- Nested `QueueExplosion` from an explosion event without a guard. Processing will recurse.
- Deleting the grid inside the explosion event. `GridMap` is still walking it.
- Using chem `ReactionPrototype` as the explosion prototype. Explosions have their own prototype path. Read `QueueExplosion`'s parameters on the file before adding a call.
