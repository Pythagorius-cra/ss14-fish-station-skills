---
name: ss14-physics-system
description: "Content-side physics on the Fish engine pin: broadphase, PreventCollideEvent, throwing, and DisarmedEvent. Use when a collision, shove, or grid contact change is needed."
type: knowledge
lifecycle: active
---

# Physics

The solver is `Robust.Shared.Physics.Systems.SharedPhysicsSystem` in RobustToolbox at the submodule commit recorded in `.gitmodules` (`36905986f6809420dbc78168fc494f91723d356b` when this skill was written). Content partials of that type are not how Fish adds a collision rule. Fish uses events on top of the existing fixtures.

`AtmosphereSystem` injects `SharedPhysicsSystem`. `SharedGunSystem` calls `Physics.SetLinearVelocity` when it inherits velocity onto a projectile. Those are call sites. New gameplay code should not reach into `SharedPhysicsSystem.Solver.cs`.

## Grid contacts without rewriting fixtures

`Content.Shared/_Fish/Maps/GridTileCollisionSystem.cs` documents the approach. Tiles with `ContentTileDefinition.EnableGridCollision == false` stay on the map. The system subscribes to `PreventCollideEvent` so engine grid-fixture generation stays unchanged. `DenseBlockerMask` is `CollisionGroup.FullTileMask`. A wall, closed airlock, or other full-tile fixture still blocks. The system depends on `SharedMapSystem`, `SharedTransformSystem`, `SharedBroadphaseSystem`, and `TurfSystem`.

The tile is `FloorTransparent` in `Resources/Prototypes/_Fish/Tiles/transparent.yml` with `enableGridCollision: false`. The field default on `ContentTileDefinition` is `true` (`Content.Shared/Maps/ContentTileDefinition.cs`, marked `Fish-edit`). The test is `Content.IntegrationTests/Tests/_Fish/TransparentTileGridCollisionTest.cs`.

## Shove

`DisarmedEvent` is the push event. `SharedStaminaSystem` handles it first. `SharedCuffableSystem.Fish` subscribes `after: [typeof(SharedStaminaSystem)]` and ignores the event unless `Handled` is true. A physics change that stops setting `Handled` on a successful shove will also stop the cuff-breakout interrupt. `UnhandledDisarm_DoesNotInterruptBreakout` locks that.

## Throwing

`Content.Shared/Throwing/ThrowingSystem.cs` is the content API. `SharedGunSystem.EjectCartridge` calls `ThrowingSystem.TryThrow` with a small speed (`5f`) after `TransformSystem.AttachToGridOrMap`. Sunrise has `Content.Shared/_Sunrise/Throwing/ThrowingSystem.Modifiers.cs`. Fish casing code did not add a third throw system.

Pulling is `Content.Shared/Movement/Pulling/Systems/PullingSystem.cs`. It is not `PhysicsComponent` by itself. A pull interaction should go through `PullingSystem`, not by writing `LinearVelocity`.

## Related skills

- `ss14-throwing` — TryThrow and casing eject
- `ss14-combat-damage` — TryChangeDamage, DisarmedEvent
- `ss14-mapping` — FloorTransparent, enableGridCollision
- `ss14-shuttles` — CanFTL, docking, ObrCallSystem
- `ss14-buckle` — SharedBuckleSystem vs pulling

## Antipatterns

- Generating new grid fixtures for transparent tiles. `GridTileCollisionSystem` exists so that generation stays stock.
- Setting `EnableGridCollision` false and also deleting the tile's physics. The tile remains. Only the grid-grid collide is filtered, and dense blockers still collide.
- Cancelling cuff logic on every collision. Only a handled disarm does it, and only on the server.
- Calling `SetLinearVelocity` from a predicted shared handler without the gun system's existing structure. Mispredicted velocity is replayed by the prediction loop and looks like jitter.
