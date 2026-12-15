---
name: ss14-cloning
description: "CloningSystem and cloning consoles. Use when a clone pod or the mind transfer into a clone changes."
type: knowledge
lifecycle: active
---

# Cloning

`Content.Server/Cloning/CloningSystem.cs` and `CloningSystem.Subscriptions.cs` are the server. Shared types are `Content.Shared/Cloning/SharedCloningSystem.cs`. The client is `Content.Client/Cloning/CloningSystem.cs`. There is also `Content.Client/CloningConsole/`.

A clone body is a new entity. The mind move uses `SharedMindSystem`, not a second copy of the player session. `GhostRoleSystem.GhostRoleInternalCreateMindAndTransfer` is the ghost-role path. Cloning should not call `forceghostrole`.

IPC cloning has to respect `FishIpc` if the result is an IPC body: battery, `Respirator` with zero asphyxiation, and `FishIpcModuleHost`. Copying a human organ set onto that body conflicts with the chassis. Read `ipc.yml` before special-casing the pod.

`IsCharacterDeadPhysically` and `IsCharacterUnrevivablePhysically` on `SharedMindSystem` are the checks for whether a body can return. Do not invent a third bool on the profile.

## Related skills

- `ss14-mind` — SharedMindSystem, objectives
- `ss14-medical` — health analyzer, IPC welding heal
- `ss14-body` — BodySystem, surgery organs
- `ss14-species` — SpeciesPrototype, IPC respirator

## Antipatterns

- Spawning the clone with `SpawnEntity` and skipping the mind transfer.
- Wiping the mind before the transfer succeeds. `WipeMind` clears the character.
- Giving the clone the original entity's `HandOfferComponent`. That component's `Item` uid may not exist on the new body. `Dirty` of a stale offer is a bad state. Unequip already removes offers when the item leaves the hand. A new body should not start with one.
