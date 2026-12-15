---
name: ss14-clothing
description: "Clothing slots, inventory, and Fish visor overlays. Use when a uniform, hardsuit, or visor sprite changes."
type: knowledge
lifecycle: active
---

# Clothing and inventory

`Content.Shared/Inventory/InventorySystem.cs` is the slot API. Server and client subclasses are `Content.Server/Inventory/ServerInventorySystem.cs` and `Content.Client/Inventory/ClientInventorySystem.cs`. Loadouts place items into these slots. See `ss14-loadouts-system`.

`AccessReaderSystem.FindAccessItemsInventory` searches equipped items. An ID in a backpack is not the same search as an ID in the ID slot. Use the access system rather than scanning slots in clothing code.

Fish visors: `Content.Client/_Fish/Clothing/VisorOverlay.cs`, `VisorOverlaySystem.cs`, and `Content.Shared/_Fish/Clothing/VisorExamineSystem.cs`. Examine text for a visor goes through the examine system. The overlay is client-only.

Kitsune tails in hardsuits were PR #317. That change is a sprite layer on the suit, not a new species field. Look at the kitsune clothing prototype before adding a second tail component.

`UnremoveableComponent` on a suit blocks `CanHandOff`. Equip and unequip still use inventory. Do not mark a normal jumpsuit unremoveable to keep a loadout from being dropped.

Tests: `Content.IntegrationTests/Tests/_Fish/Clothing/ClothingMedalsTest.cs`.

## Related skills

- `ss14-storage` — storage insert vs hands / modules
- `ss14-species` — SpeciesPrototype, IPC respirator
- `ss14-loadouts-system` — roleLoadout; #683 IPC grants not merged
- `ss14-ipc-borg-modules` — FishIpcModuleHost maxModules:4 vs BorgModule

## Antipatterns

- Spawning a loadout item into the hand and into the slot. `startingGear` plus `roleLoadout` duplicates gear. The loadout skill says hidden roles keep `startingGear` and visible roles should not list the same required item in both.
- Drawing a visor overlay from `Content.Server`. The server sends the component. `VisorOverlaySystem` is the client.
- Using `FishIpcModuleMeson` as a glasses prototype. The meson module is a chassis module whose description says it protects eyes from welding and does not show walls or block flashes.
