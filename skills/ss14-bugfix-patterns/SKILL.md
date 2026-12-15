---
name: ss14-bugfix-patterns
description: "Bugfix patterns taken from merged Fish Station PRs #687, #686, #654, and #694: hand offers, spent casings, cuff breakout, IPC module caps. Use when a small interaction or prototype bug needs a _Fish partial instead of a new framework."
type: knowledge
lifecycle: active
---

# Bugfix patterns from merged Fish Station PRs

These four PRs are on `master` of `makura-games/fish-station`. Copy their shape: one check method, a partial under `_Fish`, a marker in the vanilla call site, and an integration test that names the contract. Why those shapes were chosen, how the PR body was written, and how CodeRabbit threads were closed is `ss14-pythagorius-workflow`.

## Hand offer, PR #687

Alt+LMB offer lives in `Content.Shared/_Fish/Hands/HandOfferSystem.cs`. `CanOffer`, `CanTake`, and `DoTake` all call `CanHandOff`.

`CanHandOff` returns false when any of these is true:

1. The item has `VirtualItemComponent` (`Content.Shared/Inventory/VirtualItem/VirtualItemComponent.cs`).
2. The item has `UnremoveableComponent` (`Content.Shared/Interaction/Components/UnremoveableComponent.cs`).
3. `SharedBorgSystem.IsBorgModuleContent` is true (`Content.Shared/_Fish/Silicons/Borgs/SharedBorgSystem.HandOffer.cs`).
4. `SharedHandsSystem.CanDrop` is false.

The comment on `CanHandOff` records why the virtual-item check cannot be left to `TryDrop`: `TryDrop` on a virtual item returns success and deletes the item. Borg module hands are not marked `UnremoveableComponent` because their containers use a whitelist, so the borg check is separate.

`IsBorgModuleContent` is true when the item is inside an entity with `BorgModuleComponent`, when `BorgModuleComponent.InstalledEntity` is the holder, or when the held hand id equals `{GetNetEntity(module)}-hand-{index}` from `ItemBorgModuleComponent.Hands`.

`HandOfferComponent` stores `Item` and `Target` as `[AutoNetworkedField]`. Only `Target` may take the offer. `DidUnequipHandEvent` removes the component when the offered item leaves the hand.

Tests in `Content.IntegrationTests/Tests/_Fish/Hands/HandOfferTest.cs`:

- `OfferedItemIsTakenByTarget`
- `OfferExpiresWhenItemLeavesHands`
- `VirtualAndUnremoveableItemsCannotBeHandedOff`
- `BorgModuleItemCannotBeHandedOff`

## Spent casings, PR #686

`Content.Shared/_Fish/Weapons/Casings/SpentCasingSystem.cs` subscribes to `SpentAmmoChangedEvent` and `SpentCasingEjectedEvent` on both `CartridgeAmmoComponent` and `HitScanCartridgeAmmoComponent`.

The flow on the server (`_net.IsServer`):

1. `MarkSpent` adds `SpentCasingComponent` unless `DeleteOnSpawn` is set.
2. `SpentAt` is `_timing.CurTime - _metadata.GetPauseTime(uid)`. The field is `[AutoPausedField]` on `SpentCasingComponent`, so unpausing shifts it. `GetPauseTime` covers the pause that is still running, because `AutoPausedField` has not been applied yet.
3. `TryArmDespawn` runs only when the casing is not in a container. It adds `TimedDespawnComponent` with `Lifetime` equal to the remaining seconds. It never lengthens an existing shorter lifetime.
4. `GettingPickedUpAttemptEvent` calls `args.Cancel()` for spent ammo and shows `fish-spent-casing-no-pickup` through `PopupEntity`.
5. `ClearSpent` removes both `SpentCasingComponent` and `TimedDespawnComponent` when the ammo is no longer spent.

CVar `fish.casing_despawn_seconds` is `FishCVars.CasingDespawnSeconds`, default `60f`, flags `CVar.SERVERONLY`. `0` means despawn on the next tick after ejection (`MinLifetimeSeconds` is `0.01f`).

Vanilla hooks, both marked:

- `SharedGunSystem.SetCartridgeSpent` raises `SpentAmmoChangedEvent`.
- `SharedGunSystem.EjectCartridge` raises `SpentCasingEjectedEvent`.
- `SharedGunSystem.Revolver` deletes caseless ammo (`DeleteOnSpawn`) with `Del` on the server after clearing the cylinder slot. That path does not spawn a spent casing.
- `Content.Server/_Sunrise/Execution/ExecutionSystem.cs` sets `Spent` itself and raises `SpentAmmoChangedEvent` because execution does not call `SetCartridgeSpent`.

Tests in `Content.IntegrationTests/Tests/_Fish/Weapons/SpentCasingTest.cs`:

- `LooseRounds_OnlySpentCasingsDespawnAndRejectPickup`
- `Revolver_SpentCasingCountsFromShot_LiveEjectStays`
- `Pump_SpentShellDespawnsAfterCycle_LiveShellStays`

CodeRabbit on that PR: do not assert inside `WaitPost`; do not use `Within(1.5)` around `59f`, because a mistaken full `60f` lifetime still passes; do not let pause time consume the lifetime.

## Handcuff breakout, PR #654

`HandcuffComponent.BreakoutTime` changed from `15f` to `60f` in the component default. Prototypes that set `breakoutTime` keep their own value:

| Prototype | `breakoutTime` | File |
| --- | --- | --- |
| `Handcuffs` | inherits `60` | `Resources/Prototypes/Entities/Objects/Misc/handcuffs.yml` does not set the field |
| `Cablecuffs` | `3` | same file |
| `Zipties` | `3` | same file |
| `AbductorHandcuffs` | `30` | `Resources/Prototypes/_Sunrise/Entities/Objects/Misc/handcuffs.yml` |
| Blood cult cuffs | `15` | `Resources/Prototypes/_Sunrise/BloodCult/Entities/Items/cuff.yml` |

`UncuffTime` is still `3.5f`. Self-breakout uses `BreakoutTime`. Someone else removing cuffs uses `UncuffTime`. `ModifyUncuffDurationEvent` can change either.

`Content.Shared/Cuffs/SharedCuffableSystem.cs` stores the id from `TryStartDoAfter` on `CuffableComponent.SelfBreakoutDoAfter` only when the user is the cuffed entity. The DoAfter is `UnCuffDoAfterEvent` with `BreakOnMove`, `BreakOnDamage`, `NeedHand`, `RequireCanInteract = false`, and `DistanceThreshold = 1f`.

`Content.Shared/_Fish/Cuffs/SharedCuffableSystem.Fish.cs` subscribes to `DisarmedEvent` with `after: [typeof(SharedStaminaSystem)]`. The handler returns unless `args.Handled` is true, and it returns on the client (`_net.IsClient`). `TryInterruptSelfBreakout` sets `BreakoutInterruptedByPush`, calls `_doAfter.Cancel`, and clears the id. `OnCuffableDoAfter` then shows `fish-cuffable-breakout-interrupted` instead of the generic fail popup. A helper uncuff is not stored as a self-breakout, so a push does not cancel it.

Tests in `Content.IntegrationTests/Tests/_Fish/Cuffs/FishCuffBreakoutPushInterruptTest.cs`:

- `HandcuffBreakoutTime_DefaultIsSixtySeconds`
- `SuccessfulPush_InterruptsSelfBreakoutDoAfter`
- `UnhandledDisarm_DoesNotInterruptBreakout`
- `HelperUncuff_IsNotTrackedAsSelfBreakout`

## IPC module cap and omnitool, PR #694

`FishIpcModuleHost.maxModules` in `Resources/Prototypes/_Fish/Ipc/ipc.yml` is `4`. The whitelist tag is `FishIpcModule`.

`SharedFishIpcModuleSystem.CanInsertModule` rejects the insert when:

- `ContainedEntities.Count >= MaxModules` (`fish-ipc-module-too-many`)
- the whitelist fails (`fish-ipc-module-whitelist-deny`)
- the same entity prototype is already installed (`fish-ipc-module-duplicate`)
- `FishIpcModuleComponent.ExclusionGroup` matches an installed module (`fish-ipc-module-exclusion`)
- `FishIpcModuleInsertAttemptEvent.Cancelled` is set

`FishIpcModuleToolHand` sets `toolPrototype: Omnitool` in `Resources/Prototypes/_Fish/Ipc/Modules/modules.yml`. The test name is `ToolHand_SpawnsOmnitool`.

`MaxModulesCapIsEnforced` inserts three modules, accepts `FishIpcModuleToolHand` as the fourth, rejects `FishIpcModuleNanoRepair` as the fifth, and asserts the count is `4`. `ExclusionGroupBlocksSecondVisionModule` covers the `vision` group used by medical, security, meson, and night-vision modules.

## Shape to copy

1. Put the new rule in one method that every entry point calls. `CanHandOff` and `CanInsertModule` are the models.
2. If a vanilla system sets state without raising the event you subscribe to, raise the event at that call site. Execution did not go through `SetCartridgeSpent`.
3. If the check only makes sense after another system has decided, subscribe with `after:`. The cuff interrupt is after `SharedStaminaSystem` and only runs when `DisarmedEvent.Handled` is already true.
4. Server-only mutation checks `_net.IsServer` or bails on `_net.IsClient`. Do not add a networked component just to drive a despawn timer. `SpentCasingComponent` is not a `[NetworkedComponent]`.
5. Add the integration test in `Content.IntegrationTests/Tests/_Fish/<Area>/` and name the method after the contract, not after the ticket.

## Related skills

- `ss14-skill-evals` — scenarios to verify an agent picked the right skill
- `ss14-anti-hallucination` — known false claims agents must not invent
- `ss14-skill-router` — symptom → skill entry map
- `ss14-pythagorius-workflow` — PR body shape, Can* gates, CodeRabbit agree/decline templates
- `ss14-interaction-system` — HandOfferSystem.CanHandOff
- `ss14-virtual-items` — VirtualItem / Unremoveable vs borg hands
- `ss14-weapons-guns` — SetCartridgeSpent, eject, execution raise
- `ss14-doafter-system` — TryStartDoAfter, Cancel, cuff breakout id
- `ss14-combat-damage` — TryChangeDamage, DisarmedEvent
- `ss14-ipc-borg-modules` — FishIpcModuleHost maxModules:4 vs BorgModule
- `ss14-tests-authoring` — WaitPost / WaitAssertion, Fish integration tests
- `ss14-cvars-system` — FishCVars including fish.casing_despawn_seconds

## Antipatterns these PRs hit

- Calling `TryDrop` to test whether a virtual item may be given away. The drop deletes it and returns true.
- Treating every `HandcuffComponent` as a 60 second breakout. `Cablecuffs` and `Zipties` set `breakoutTime: 3`.
- Starting `TimedDespawnComponent` while the casing is still in the gun. The timer is armed from `EntGotRemovedFromContainerMessage` and from `MarkSpent` only when the entity is not contained.
- Using `IRobustRandom` or `CurTime` without pause compensation for a lifetime that must survive admin pause.
- Updating `maxModules` without updating `MaxModulesCapIsEnforced`.
- Cancelling a DoAfter on every `DisarmedEvent`, including ones stamina did not handle.
