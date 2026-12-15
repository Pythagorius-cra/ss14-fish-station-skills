---
name: ss14-bugfix-patterns
description: "Bugfix patterns taken from merged Fish Station PRs #687, #686, #654, and #694: hand offers, spent casings, cuff breakout, IPC module caps. Use when a small interaction or prototype bug needs a _Fish partial instead of a new framework."
type: knowledge
lifecycle: active
---

# Bugfix patterns from merged Fish Station PRs

Copy the **shape**, not the ticket folklore: one check method, a partial under `_Fish`, a marker in the vanilla call site, and an integration test that names the contract. Why those shapes were chosen and how threads were closed: `ss14-pythagorius-workflow`.

Exemplars on `master` (historically `#687` hand offer, `#686` casings, `#654` cuff interrupt, `#694` IPC cap). Re-open a PR only when you need the exact diff.

## Shape to copy (timeless)

1. Put the new rule in **one method** every entry point calls (`CanHandOff`, `CanInsertModule`).
2. If a vanilla system sets state without raising the event you subscribe to, **raise the event** at that call site.
3. If the check only makes sense after another system has decided, subscribe with `after:` and bail unless the prior system marked success (`Handled`).
4. Server-only mutation checks `_net.IsServer` (or bails on `_net.IsClient`). Do not network a component solely to drive a despawn timer.
5. Add the integration test under `Content.IntegrationTests/Tests/_Fish/<Area>/` and name the method after the contract.

## Hand offer (CanHandOff)

**Paths:** `Content.Shared/_Fish/Hands/HandOfferSystem.cs`, borg helper `Content.Shared/_Fish/Silicons/Borgs/SharedBorgSystem.HandOffer.cs`, tests `…/Tests/_Fish/Hands/HandOfferTest.cs`.

`CanOffer` / `CanTake` / `DoTake` all call `CanHandOff`. Refusal when any of:

1. `VirtualItemComponent`
2. `UnremoveableComponent`
3. `SharedBorgSystem.IsBorgModuleContent`
4. `SharedHandsSystem.CanDrop` is false

**Why not TryDrop:** `TryDrop` on a virtual item returns success and deletes. Borg module hands are often not `Unremoveable` (whitelist containers) — hence a separate check. `IsBorgModuleContent`: search that name; hand id pattern historically `{NetEntity}-hand-{index}` from `ItemBorgModuleComponent.Hands`.

`HandOfferComponent` stores `Item` and `Target` as networked fields; only `Target` may take; unequip clears the offer.

## Spent casings (server timer)

**Paths:** `Content.Shared/_Fish/Weapons/Casings/SpentCasingSystem.cs` (+ component), gun hooks in `SharedGunSystem` (search `SpentAmmoChangedEvent` / `SpentCasingEjectedEvent`), execution raise in `Content.Server/_Sunrise/Execution/ExecutionSystem.cs`, tests `…/Tests/_Fish/Weapons/SpentCasingTest.cs`.

Server flow (`_net.IsServer`):

1. `MarkSpent` adds `SpentCasingComponent` unless `DeleteOnSpawn`.
2. `SpentAt` is pause-aware (`[AutoPausedField]` + current `GetPauseTime` in age math).
3. `TryArmDespawn` only when **not** in a container; sets `TimedDespawnComponent.Lifetime` to remaining seconds; never lengthens a shorter existing lifetime.
4. Pickup cancelled + `PopupEntity` for spent ammo.
5. `ClearSpent` removes spent + timed despawn when ammo is live again.

CVar: `fish.casing_despawn_seconds` on `FishCVars` (`SERVERONLY`) — see `ss14-cvars-system`. Caseless revolver delete stays server `Del` after clearing the cylinder — do not also mark spent casing.

## Handcuff breakout interrupt

**Paths:** `HandcuffComponent` (`BreakoutTime` DataField), prototypes under `Resources/Prototypes/**/handcuff*` / BloodCult cuff YAML, Fish partial `Content.Shared/_Fish/Cuffs/SharedCuffableSystem.Fish.cs`, tests `…/Tests/_Fish/Cuffs/FishCuffBreakoutPushInterruptTest.cs`.

**Invariants:**

- Self-breakout uses `BreakoutTime`; helper uncuff uses `UncuffTime`; either can be modified by events.
- Store DoAfter id as self-breakout **only** when the user is the cuffed entity.
- Push interrupt: subscribe `DisarmedEvent` `after: SharedStaminaSystem`, require `args.Handled`, bail on client, cancel only the tracked self-breakout id.
- Do **not** assume every prototype is 60s — `rg breakoutTime Resources/Prototypes`.

## IPC module cap / tool hand

**Paths:** host prototype `Resources/Prototypes/_Fish/Ipc/ipc.yml` (`maxModules`), modules YAML, `SharedFishIpcModuleSystem.CanInsertModule`, integration tests under `Content.IntegrationTests/Tests/_Fish/Ipc/`.

`CanInsertModule` rejects on cap, whitelist, duplicate prototype, exclusion group, or cancelled insert attempt event — confirm strings/branches in that method. Tool-hand module: read `toolPrototype` on `FishIpcModuleToolHand` (historically `Omnitool`). Cap test must insert up to cap and reject cap+1 without relying on stale module counts in comments.

**Not this skill:** open `#683` role loadouts / sealed battery — draft `ss14-fish-ipc-role-modules`.

## How to re-verify quickly

```bash
rg -n "CanHandOff|IsBorgModuleContent" Content.Shared/_Fish
rg -n "MarkSpent|TryArmDespawn|SpentAmmoChangedEvent" Content.Shared/_Fish Content.Shared/Weapons Content.Server/_Sunrise/Execution
rg -n "SelfBreakoutDoAfter|OnFishDisarmed" Content.Shared/_Fish/Cuffs Content.Shared/Cuffs
rg -n "CanInsertModule|maxModules" Content.Shared/_Fish/Ipc Resources/Prototypes/_Fish/Ipc
```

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
- `ss14-ipc-borg-modules` — FishIpcModuleHost vs BorgModule
- `ss14-tests-authoring` — WaitPost / WaitAssertion, Fish integration tests
- `ss14-cvars-system` — FishCVars including fish.casing_despawn_seconds

## Antipatterns these PRs hit

- Calling `TryDrop` to test whether a virtual item may be given away.
- Treating every `HandcuffComponent` as a 60 second breakout.
- Starting `TimedDespawnComponent` while the casing is still in the gun.
- Using `IRobustRandom` or raw `CurTime` without pause compensation for a lifetime that must survive admin pause.
- Updating `maxModules` without updating the cap integration test.
- Cancelling a DoAfter on every `DisarmedEvent`, including ones stamina did not handle.
