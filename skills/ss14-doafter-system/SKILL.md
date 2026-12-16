---
name: ss14-doafter-system
description: "DoAfterArgs, TryStartDoAfter, and Cancel as used by Fish handcuff breakout. Use when adding a timed action or when a push, move, or damage event must interrupt one."
type: knowledge
lifecycle: active
---

# DoAfter

The implementation is `Content.Shared/DoAfter/SharedDoAfterSystem.cs` plus `SharedDoAfterSystem.Update.cs`. Arguments are `Content.Shared/DoAfter/DoAfterArgs.cs`. The event payload is a `DoAfterEvent` subclass serialized with the do-after.

## Timeless rules

1. **Start with `TryStartDoAfter`** — there is no `StartDoAfter`. Store `DoAfterId` when something else must cancel that bar.
2. **Cancel the stored id**, not every do-after on the entity. Set interrupt flags **before** `Cancel` if the completion handler reads them synchronously.
3. **A shove interrupt is `DisarmedEvent` after stamina with `Handled` true** — not `BreakOnDamage` and not every push (`ss14-combat-damage`).
4. **Popups use `PopupEntity`** — obsolete `PopupPredicted` / `PopupClient` wrappers are not used on the Fish interrupt path.
5. **Prototype times beat component defaults** — re-read cuff YAML for Cablecuffs/Zipties/cult; do not assume `60f` everywhere.

## How to re-verify

| Topic | Path / search |
| --- | --- |
| Start / cancel | `SharedDoAfterSystem.cs` — `TryStartDoAfter`, `Cancel`, `IsRunning` |
| Args defaults | `Content.Shared/DoAfter/DoAfterArgs.cs` |
| Fish cuff interrupt | `Content.Shared/_Fish/Cuffs/SharedCuffableSystem.Fish.cs` — `TryInterruptSelfBreakout` |
| Uncuff args | `SharedCuffableSystem.TryUncuff` — `DoAfterArgs` |
| IPC APC multiplier | `Resources/Prototypes/_Fish/Ipc/Modules/modules.yml` — `FishIpcApcAdapterModule` |
| Construction step timers | graph YAML `doAfter:` — `ss14-construction` |

## Start and cancel

```csharp
public bool TryStartDoAfter(DoAfterArgs args, [NotNullWhen(true)] out DoAfterId? id, DoAfterComponent? comp = null)
public void Cancel(DoAfterId? id, DoAfterComponent? comp = null, bool force = false)
public bool IsRunning(DoAfterId? id, DoAfterComponent? comp = null)
```

There is no `StartDoAfter` method. Call `TryStartDoAfter`. Store the `DoAfterId` if something else must cancel that specific bar. `IsRunning` is false after cancel and after the bar finishes.

`CuffableComponent.SelfBreakoutDoAfter` is that stored id. `TryInterruptSelfBreakout` in `Content.Shared/_Fish/Cuffs/SharedCuffableSystem.Fish.cs` returns false when the id is null or `IsRunning` is false. On a live bar it sets `BreakoutInterruptedByPush = true` before `Cancel`, because `Cancel` raises `UnCuffDoAfterEvent` synchronously and `OnCuffableDoAfter` reads the flag.

## Args that the cuff breakout sets

From `SharedCuffableSystem.TryUncuff`:

```csharp
var doAfterEventArgs = new DoAfterArgs(EntityManager, user, uncuffTime, new UnCuffDoAfterEvent(), target, target, cuff)
{
    BreakOnMove = true,
    BreakOnWeightlessMove = false,
    BreakOnDamage = true,
    NeedHand = true,
    RequireCanInteract = false,
    DistanceThreshold = 1f
};
```

`uncuffTime` is `HandcuffComponent.BreakoutTime` when `user == target`, otherwise `UncuffTime`. `ModifyUncuffDurationEvent` can replace it. The Fish default of `BreakoutTime` is `60f`. `Cablecuffs` and `Zipties` set `breakoutTime: 3` on the prototype, so their bars are 3 seconds.

Fields on `DoAfterArgs` that callers also use elsewhere:

| Field | Default in the struct |
| --- | --- |
| `BreakOnHandChange` | `true` |
| `BreakOnDropItem` | `true` |
| `BreakOnMove` | `false` |
| `BreakOnWeightlessMove` | `true` |
| `MovementThreshold` | `0.3f` |
| `DistanceThreshold` | `1.5f` |
| `BreakOnDamage` | `false` |
| `RequireCanInteract` | `true` |
| `BlockDuplicate` | `true` |
| `CancelDuplicate` | `true` |
| `NeedHand` | `false` |

Damage that should not cancel a bar passes `interruptsDoAfters: false` to `DamageableSystem.TryChangeDamage`. The default of that parameter is `true`, so a normal hit cancels do-afters that set `BreakOnDamage`.

## Push interrupt is not BreakOnDamage

Full cuff fix shape: `ss14-bugfix-patterns`. Combat side of the shove: `ss14-combat-damage`. A successful shove is `DisarmedEvent` after `SharedStaminaSystem`, with `args.Handled` already true. The Fish handler ignores the client and ignores an unhandled disarm. That is tested by `UnhandledDisarm_DoesNotInterruptBreakout`. `HelperUncuff_IsNotTrackedAsSelfBreakout` checks that a second person removing the cuffs does not write `SelfBreakoutDoAfter`, so a later push does not cancel their bar.

## Prediction

Do-after state is networked by the engine. The Fish interrupt refuses to run when `_net.IsClient`, so the server is the authority for the cancel and for the admin log. Popups in the cancel path use `PopupEntity`. The obsolete `PopupPredicted` wrappers are not used here.

Do not cancel every do-after on the entity. Cancel the stored `DoAfterId`. `Cancel` with a null id is a no-op only if you never call it. The Fish method checks `IsRunning` first and clears a stale id.

## Other Fish do-afters

Construction graph steps carry `doAfter` seconds. `Resources/Prototypes/Recipes/Crafting/Graphs/improvised/makeshifthandcuffs.yml` uses `doAfter: 5` on the cable step. That timer is the construction system, not `UnCuffDoAfterEvent`.

IPC APC adapter text in `Resources/Prototypes/_Fish/Ipc/Modules/modules.yml` says the APC charge do-after is multiplied by `0.55` (`FishIpcApcAdapterModule`). Change that multiplier in the module system, not by editing `DoAfterArgs` globally.

## Related skills


- `ss14-skill-evals` — scenarios to verify an agent picked the right skill
- `ss14-anti-hallucination` — known false claims agents must not invent
- `ss14-skill-router` — symptom → skill entry map
- `ss14-actions` — AddAction / RemoveAction for ReleaseAction
- `ss14-combat-damage` — TryChangeDamage, DisarmedEvent
- `ss14-bugfix-patterns` — merged cuff / push interrupt fix shapes
- `ss14-interaction-system` — HandOfferSystem.CanHandOff
- `ss14-gravity` — SharedGravitySystem, BreakOnWeightlessMove
- `ss14-construction` — constructionGraph, flatpacks
- `ss14-ipc-borg-modules` — FishIpcModuleHost maxModules:4 vs BorgModule

## Antipatterns

- Calling `Cancel` on the entity instead of the stored id and wiping unrelated bars.
- Setting `BreakoutInterruptedByPush` after `Cancel`. The event runs inside `Cancel`.
- Treating `BreakoutTime` as the duration for a helper. Helpers use `UncuffTime` unless `ModifyUncuffDurationEvent` changes it.
- Assuming a push always cancels. `DisarmedEvent.Handled` is false when the shove fails.
- Starting a second self-breakout without `BlockDuplicate`. The cuff path relies on `TryResetDelay` for the owner before `TryStartDoAfter`.
