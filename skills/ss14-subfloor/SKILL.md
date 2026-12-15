---
name: ss14-subfloor
description: "SubFloorHideSystem and tiles marked as subfloor. Use when pipes, wires, or a tile's subfloor flag change visibility."
type: knowledge
lifecycle: active
---

# Subfloor

`Content.Shared/SubFloor/SharedSubFloorHideSystem.cs`, `Content.Server/SubFloor/SubFloorHideSystem.cs`, and `Content.Client/SubFloor/SubFloorHideSystem.cs` hide entities under floor tiles.

`FloorTransparent` sets `isSubfloor: false` in `transparent.yml`. It is a floor you can see through for grid collision, not a subfloor tile. Do not set `isSubfloor: true` on it to "fix" cameras. The collision flag is `enableGridCollision`.

Pipes and wires live in the subfloor layer. `NodeContainerSystem` is the pipe graph. Device linking is the signal graph. Subfloor hide is only visibility.

`FishIpcModuleMeson` says it protects eyes from welding and does not show walls. It is not a subfloor reveal. Night vision and thermal overlays are `Content.Client/_Fish/Graphics/Vision/`.

## Related skills

- `ss14-mapping` — FloorTransparent, enableGridCollision
- `ss14-atmos-system` — AtmosphereSystem, vents, grid welding
- `ss14-power-apc` — ApcSystem, ObrNadzor blackout set

## Antipatterns

- Toggling `SubFloorHideSystem` from `GridTileCollisionSystem`. One system filters `PreventCollideEvent`. The other hides entities.
- Revealing subfloor on the server by deleting the tile. The client hide system is the visibility switch.
- Using `Appearance.SetData` for subfloor if the hide system already has a component for it. Read `SharedSubFloorHideSystem` before adding a second visual path.
