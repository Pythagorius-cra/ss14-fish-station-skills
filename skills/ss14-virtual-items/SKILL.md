---
name: ss14-virtual-items
description: "VirtualItemComponent and UnremoveableComponent as they block drops and Fish hand offers. Use when a hand slot is occupied by a proxy item, a borg module hand, or an ObrNadzor session."
type: knowledge
lifecycle: active
---

# Virtual items and unremoveable items

`VirtualItemComponent` is a real item entity that occupies a hand or inventory slot on behalf of another entity. It is **not** the admin virtual controller (separate upstream skills in the game repo).

## Timeless rules

1. **Hand-off policy** refuses virtual and unremoveable items before calling `CanDrop`. Gate name: `CanHandOff` (`ss14-interaction-system`).
2. **`TryDrop` is not a probe** for virtual items — it returns true and deletes.
3. **Borg module hands** need `IsBorgModuleContent`, not a blanket `UnremoveableComponent` on every tool (module containers rely on whitelists).
4. Modes that spawn virtual items must delete matching ones on exit (`DeleteInHandsMatching`).
5. `DeleteOnDrop` on `UnremoveableComponent` is not “cannot drop” — drop can still delete; refuse transfer before that path.

## How to re-verify

| Piece | Path / search |
| --- | --- |
| Virtual component | `Content.Shared/Inventory/VirtualItem/VirtualItemComponent.cs` — field `BlockingEntity` |
| Virtual system | `Content.Shared/Inventory/VirtualItem/SharedVirtualItemSystem.cs` |
| Unremoveable | `Content.Shared/Interaction/Components/UnremoveableComponent.cs` |
| Hand-off gate | `CanHandOff` in `Content.Shared/_Fish/Hands/HandOfferSystem.cs` |
| Borg check | `IsBorgModuleContent` in `SharedBorgSystem.HandOffer.cs` |
| Tests | `VirtualAndUnremoveableItemsCannotBeHandedOff`, `BorgModuleItemCannotBeHandedOff` in `HandOfferTest.cs` |
| Nadzor session | `AddVirtualItems` / `DeleteInHandsMatching` under `Content.Server/_Fish/ObrNadzor/` |

## Components (shape)

`VirtualItemComponent`: networked, auto state; holds the blocking/owner entity uid. `UnremoveableComponent`: networked; `DeleteOnDrop` deletes on inventory removal except items only inside an unremoveable container (gibbing uses this). Read current attributes on the files above if generation flags change.

## Hand offer

`DoTake` calls `CanHandOff` again immediately before `TryDrop(..., doDropInteraction: false)`. If the receiver cannot pick up, return the item to the giver with `checkActionBlocker: false` so it is not left on the floor.

## Borg vs IPC

Borg tools spawned into hands by `ItemBorgModuleComponent` are blocked via `IsBorgModuleContent` (hand id pattern in that method). IPC tool hands (`FishIpcModuleToolHand` / `toolPrototype`) are a different mechanism — do not route them through the borg check unless the item is actually inside a `BorgModuleComponent` container. Confirm `toolPrototype` in `Resources/Prototypes/_Fish/Ipc/Modules/modules.yml`.

## ObrNadzor

Session overview: `ss14-obr-nadzor`. Takeover adds virtual items after eye/action setup; `EndSession` deletes matching virtual items before removing eye relay. The eye entity uses nadzor eye comps — not `VirtualItemComponent`. Those virtual items must fail `CanHandOff`.

## Related skills


- `ss14-skill-router` — symptom → skill map (hand blocker / offer classes)
- `ss14-anti-hallucination` — TryDrop is not a hand-off probe; PopupEntity for new popups
- `ss14-interaction-system` — HandOfferSystem.CanHandOff
- `ss14-wielding` — two-hand offhand virtual items
- `ss14-ipc-borg-modules` — FishIpcModuleHost vs BorgModule
- `ss14-obr-nadzor` — oversight console hub
- `ss14-storage` — storage insert vs hands / modules
- `ss14-bugfix-patterns` — merged fix shapes

## Decision procedure

1. New “blocked hand slot” feature: prefer spawning a real `VirtualItemComponent` with a clear `BlockingEntity`, or reuse an existing gate (`CanHandOff` / borg check).
2. Before using drop success as proof an item is transferable — open `TryDrop` behavior for virtual items; assume delete-on-success until proven otherwise.
3. Ending a session/mode that called virtual-item spawn: pair every spawn path with `DeleteInHandsMatching` (or equivalent) in teardown; make teardown idempotent.
4. IPC tool hands vs borg module hands: different mechanisms — read module YAML / `IsBorgModuleContent` before merging checks.
5. Integration coverage: when adding a new refusal class, extend `HandOfferTest` with a named contract method rather than relying on manual playtests alone.

## Quality check

1. Offer a normal item — take succeeds for the target only.
2. Offer a virtual / unremoveable / borg-module item — verb refused; item still present after a failed attempt.
3. End nadzor (or similar) session — no leftover virtual items in hands; relay cleared (`ss14-obr-nadzor`).

## Antipatterns

- Using `TryDrop` or `CanDrop` alone as the transfer policy.
- Adding `UnremoveableComponent` to every borg hand item instead of `IsBorgModuleContent`.
- Forgetting `DeleteInHandsMatching` when ending a mode that spawned virtual items.
- Treating `DeleteOnDrop` as “cannot drop”.
- Describing the admin virtual controller skills as this component.
