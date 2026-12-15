---
name: ss14-mapping
description: "MappingSystem autosave, tile definitions, transparent grid collision, and map validation. Use when a map, tile, or grid fixture changes."
type: knowledge
lifecycle: active
---

# Mapping

`Content.Server/Mapping/MappingSystem.cs` autosaves maps. It uses `IConsoleHost`, `IGameTiming`, `IConfigurationManager`, `SharedMapSystem`, and `IResourceManager`. The client counterpart is `Content.Client/Mapping/MappingSystem.cs`. Map migration on load is `Content.Server/Maps/MapMigrationSystem.cs`.

CI for map files is `.github/workflows/validate_mapfiles.yml`. The map renderer workflow is `.github/workflows/build-map-renderer.yml`. The project `Content.MapRenderer` is the renderer. Do not hand-edit a generated render and expect that workflow to accept it as source.

## Tiles

`ContentTileDefinition` in `Content.Shared/Maps/ContentTileDefinition.cs` has Fish field `enableGridCollision`, default `true`. `FloorTransparent` sets it false:

`Resources/Prototypes/_Fish/Tiles/transparent.yml`

```yaml
- type: tile
  id: FloorTransparent
  name: tiles-transparent-floor
  sprite: /Textures/_Fish/Tiles/transparent.png
  baseTurf: Space
  enableGridCollision: false
  sturdy: true
```

`deconstructTools` is `[ Prying ]`. `itemDrop` is `SheetGlass1`. The locale key `tiles-transparent-floor` is a loc id, unlike entity prototypes that store English in `name`.

`Content.Shared/_Fish/Maps/GridTileCollisionSystem.cs` cancels grid-grid `PreventCollideEvent` on those tiles unless a fixture in `CollisionGroup.FullTileMask` occupies the cell. The system keeps query caches and a `PreventCollide` subscription instead of regenerating whole-grid fixtures every time — see `ss14-ecs-systems` hot-path notes. The test is `Content.IntegrationTests/Tests/_Fish/TransparentTileGridCollisionTest.cs` (empty transparent / wall / airlock open-close / steel). PR **`#318`** added this (engine hook also needs `ITileDefinition.EnableGridCollision` on the RobustToolbox commit Fish pins).

Placing the tile on a map does not remove the grid. Two grids can occupy the same cells until a wall or a closed airlock is there. Opening an airlock removes the dense blocker again so pass-through returns. Mappers who want a window to still block shuttles need a dense blocker, not only the transparent turf.

### MUST / MUST NOT (transparent tiles)

1. MUST keep `enableGridCollision: false` only on tiles that should be non-hard for empty cells.
2. MUST rely on Impassable / HighImpassable anchored blockers for walls and closed airlocks.
3. MUST NOT rename `FloorTransparent` without `MapMigrationSystem`.
4. MUST NOT treat this flag as `PreventFTLComponent`.

## Grid welding

Welding two grids is not a tile flag. It is `Content.Server/_Fish/GridWelding/GridWeldingSystem.cs` and `GridWeldingSystem.Merge.cs`, with atmos in `AtmosphereSystem.GridWelding.cs`. Tests live in `Content.IntegrationTests/Tests/_Fish/GridWelding/`. A map that depends on a welded result should be saved after the weld, not left as two grids plus a note.

## Related skills

- `ss14-physics-system` — PreventCollideEvent, shoves, throwing
- `ss14-shuttles` — CanFTL, docking, ObrCallSystem
- `ss14-subfloor` — SubFloorHideSystem
- `ss14-construction` — constructionGraph, flatpacks
- `ss14-atmos-system` — AtmosphereSystem, vents, grid welding
- `ss14-doors` — DoorSystem and bolts (closed airlock as dense blocker)
- `ss14-ecs-systems` — EntitySystem order, EntityQuery, _Fish partials, Try/Can/Do
- `ss14-skill-router` — symptom → skill entry map
- `ss14-pythagorius-workflow` — PR body shape, Can* gates, CodeRabbit agree/decline templates

## Antipatterns

- Setting `enableGridCollision: false` on a wall tile. Walls are the dense blocker the system looks for.
- Renaming `FloorTransparent` to `FishFloorTransparent` without a map migration. Existing maps store the tile id. `MapMigrationSystem` is how an id change ships.
- Expecting the client `MappingSystem` to save the authoritative map. Autosave is the server system.
- Using transparent tiles as a substitute for `PreventFTLComponent`. FTL checks mass and components, not this collision flag.
