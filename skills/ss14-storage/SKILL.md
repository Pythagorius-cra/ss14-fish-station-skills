---
name: ss14-storage
description: "SharedStorageSystem insert path and how it differs from hands, borg modules, and IPC module hosts. Use when a bag, implant case, or container whitelist changes."
type: knowledge
lifecycle: active
---

# Storage

`Content.Shared/Storage/EntitySystems/SharedStorageSystem.cs` inserts with `Insert` and `InsertAt`. Those methods are the storage grid. They are not `SharedHandsSystem.TryPickupAnyHand` and they are not `CanInsertModule`.

Hands: `Content.Shared/Hands/EntitySystems/SharedHandsSystem.*.cs`. Fish offer checks use `CanDrop` and `CanPickupAnyHand`.

Borg parts: `BorgModuleComponent` containers. `IsBorgModuleContent` walks parents with `SharedContainerSystem.TryGetContainingContainer`.

IPC modules: `FishIpcModuleHost.ModuleContainerId`. `CanInsertModule` checks count, whitelist, duplicate prototype, exclusion group, and `FishIpcModuleInsertAttemptEvent`.

A backpack that should accept an IPC module as an item uses storage whitelists. Installing that module into the chassis still goes through `CanInsertModule` after it is removed from the bag. Do not call `Insert` on the module host.

`EntGotRemovedFromContainerMessage` is how `SpentCasingSystem` learns a casing left a gun. Storage removal raises container events too. A subscriber that assumes every removal is an eject onto the floor must check the container id.

## Related skills

- `ss14-interaction-system` — HandOfferSystem.CanHandOff
- `ss14-ipc-borg-modules` — FishIpcModuleHost maxModules:4 vs BorgModule
- `ss14-stacks` — SharedStackSystem
- `ss14-virtual-items` — VirtualItem / Unremoveable vs borg hands

## Antipatterns

- Using `TryDrop` to move an item from a bag into a hand. Drop places it in the world. Pickup is separate, which is what `DoTake` does after a successful drop from hands.
- Bypassing `CanInsertModule` by calling `SharedContainerSystem.Insert` on the module container. The cap and the exclusion group never run.
- Treating `VirtualItemComponent` as a storage item. `CanHandOff` rejects it because `TryDrop` deletes it.
