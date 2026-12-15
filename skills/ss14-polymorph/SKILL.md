---
name: ss14-polymorph
description: "PolymorphSystem and artifact polymorph. Use when a polymorph, slime transform, or species swap changes."
type: knowledge
lifecycle: active
---

# Polymorph

`Content.Server/Polymorph/Systems/PolymorphSystem.cs` and `PolymorphSystem.Map.cs` are the transform. Artifact polymorph is `Content.Server/Xenoarchaeology/Artifact/XAE/XAEPolymorphSystem.cs`. Kitsune fox form is not this system. It is `Content.Server/_Fish/Kitsune/KitsuneTransformSystem.cs`.

A polymorph that swaps species must land on a `SpeciesPrototype` body. IPC destinations need `ExcludeFromRandomSpecies` respected if the polymorph is a random pick. `FishRandomHumanoidRestrictions` is the random-humanoid gate. A scripted polymorph can still target a specific prototype.

The mind stays with `SharedMindSystem` unless the polymorph system already moves it. Do not call `WipeMind` as part of a reversible polymorph.

## Related skills

- `ss14-species` — SpeciesPrototype, IPC respirator
- `ss14-mind` — SharedMindSystem, objectives
- `ss14-body` — BodySystem, surgery organs

## Antipatterns

- Sending kitsune through `PolymorphSystem` and the kitsune transform system. Two timers will fight. The changelog described a four-minute fox form on the kitsune system.
- Dropping `HandOfferComponent` on the floor as an item during the swap. Remove the component. The offered item is a separate entity.
- Using `XAEPolymorphSystem` for a player action. That system is an artifact effect.
