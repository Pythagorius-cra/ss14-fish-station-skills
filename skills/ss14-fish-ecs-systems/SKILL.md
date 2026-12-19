---
name: ss14-fish-ecs-systems
description: "EntitySystem shape on Fish Station: dependency order, EntityQuery, partials under _Fish, and the Try/Can/Do split. Use when adding or reviewing a system."
type: knowledge
lifecycle: active
---

# EntitySystem

A system is a sealed `EntitySystem` subclass. The engine constructs it, injects `[Dependency]` fields, then calls `Initialize`. Components hold data. Systems subscribe and mutate. No manual registration list.

Naming suffixes, file names, and dependency alias style are in the game repo skill fish-station `.agents/skills/ss14-naming-conventions`. If an example here disagrees with that skill, follow that skill.

## Timeless rules

1. **Subscribe in `Initialize`**, not in `ComponentStartup` / `Update`.
2. **`[Dependency] EntityQuery<T>` only inside `EntitySystem`** — do not assign that field with `GetEntityQuery<T>()` in `Initialize()`. Commands, HTN, UI, overlays use `IEntityManager` / `GetEntityQuery`.
3. **`Can` does not write components; `Do` / `Try` owns mutations** (popups explaining why in `Can` are allowed).
4. **Fish extensions of vanilla types keep the vanilla namespace** in `_Fish` partials; new systems use `_Fish` namespaces.
5. **Prefer `EntityQueryEnumerator` in hot paths**; `AllEntityQuery` is for paused maps (see ExpeditionMob) — do not copy it into every `Update`.

## How to re-verify

| Topic | Path / search |
| --- | --- |
| Member order | `.coderabbit.yaml` / game-repo `.agents/skills/ss14-ecs-systems` |
| EntityQuery rule | `.agents/rules/ss14-entity-query-dependencies.md` |
| Example Try/Can/Do | `HandOfferSystem` under `Content.Shared/_Fish/Hands` |
| Fish cuff partial | `Content.Shared/_Fish/Cuffs/SharedCuffableSystem.Fish.cs` |
| Paused-map query | `ExpeditionMobSystem` — `AllEntityQuery` |
| Popups | `SharedPopupSystem` — use `PopupEntity` |

## Member order

CodeRabbit reviews `*System*.cs` against this order, from `.coderabbit.yaml` and the **game-repo** skill `.agents/skills/ss14-ecs-systems` (this pack folder is `ss14-fish-ecs-systems` so it does not overwrite that engine skill):

1. `[Dependency]` fields.
2. Constants and `static readonly`.
3. Runtime caches.
4. `Initialize` and `Shutdown`.
5. Event handlers.
6. Public API (`Try`, `Can`, `Do`).
7. Other overrides such as `Update`.
8. Private helpers.
9. Nested types.

`HandOfferSystem` follows it: dependencies, `VerbPriority`, `Initialize`, `OnGetVerbs`, `OnUnequipped`, then `CanOffer`, `CanHandOff`, `TryOffer`, `DoOffer`, `CanTake`, `TryTake`, `DoTake`.

`SubscribeLocalEvent` stays in `Initialize`. The cuff partial's `InitializeFishBreakoutPushInterrupt` is called from the shared initialize path. It is not called from `Update`.

## Dependencies and queries

Inside an `EntitySystem`, cache component access with:

```csharp
[Dependency] private EntityQuery<TransformComponent> _xformQuery = default!;
```

That injection is registered by `EntitySystemManager`, not by the global IoC container. Do not put `[Dependency] EntityQuery<T>` on an `IConsoleCommand`, an HTN operator, a UI control, or an overlay. Those use `IEntityManager.TryGetComponent` or `GetEntityQuery<T>()` at the construction site. The rule file is `.agents/rules/ss14-entity-query-dependencies.md`.

Inside an `EntitySystem` (including partials), obtain `EntityQuery<TComponent>` only through `[Dependency]`. Do **not** assign that field with `GetEntityQuery<TComponent>()` in `Initialize()`. Before adding a field, check every partial of the system and reuse an existing query of the same type.

`GridTileCollisionSystem` currently stores `_gridQuery`, `_xformQuery`, and `_physicsQuery` and assigns them in `Initialize` with `GetEntityQuery`. That existing file is not the pattern for a new system. A one-method local `GetEntityQuery<T>()` call is still not a substitute for a system field.

Enumeration:

```csharp
var query = EntityQueryEnumerator<HTNComponent, TransformComponent>();
while (query.MoveNext(out var uid, out var htn, out var xform))
{
}
```

`ExpeditionMobSystem.BoostMobVision` uses `AllEntityQuery<HTNComponent, TransformComponent>()` because the expedition map is still paused and the normal enumerator would skip paused entities. The comment in `Content.Server/_Fish/Salvage/ExpeditionMobSystem.cs` says to call it once after mobs spawn. Do not copy `AllEntityQuery` into an `Update` loop.

Put the rarer component first when the engine requires that ordering for the enumerator you are using. Do not allocate LINQ in `Update`.

## Partials and namespaces

Large vanilla systems are already partial: `SharedGunSystem`, `SharedCuffableSystem`, `ConstructionSystem`, `ShuttleSystem`, `AtmosphereSystem`. Fish behavior that must touch a vanilla type is another partial file under `_Fish`.

`Content.Shared/_Fish/Cuffs/SharedCuffableSystem.Fish.cs` keeps `namespace Content.Shared.Cuffs` and adds `InitializeFishBreakoutPushInterrupt`. `Content.Shared/_Fish/Silicons/Borgs/SharedBorgSystem.HandOffer.cs` keeps `namespace Content.Shared.Silicons.Borgs` and disables `IDE0130` with a comment that the partial has to keep the original namespace.

A new system that does not extend a vanilla type uses a `_Fish` namespace. `HandOfferSystem` is `Content.Shared._Fish.Hands`. `SpentCasingSystem` is `Content.Shared._Fish.Weapons.Casings`. `ObrNadzorSystem` is split into `ObrNadzorSystem.cs`, `ObrNadzorSystem.Blackout.cs`, `ObrNadzorSystem.Observe.cs`, and `ObrNadzorSystem.Takeover.cs`.

## Events

Directed: `SubscribeLocalEvent<Comp, Event>(Handler)`.

Ordered: the cuff interrupt passes `after: [typeof(SharedStaminaSystem)]` so `DisarmedEvent.Handled` is already set.

Raising: `RaiseLocalEvent(uid, ref ev)`. `SetCartridgeSpent` raises `SpentAmmoChangedEvent` after it writes `CartridgeAmmoComponent.Spent`. Execution cannot use that method, so `ExecutionSystem` raises the same event itself. A subscriber that assumes every spent casing comes from `SetCartridgeSpent` misses executions.

`FishIpcModuleInsertAttemptEvent` is raised on both the host and the module. `CanInsertModule` returns false when `Cancelled` is set. That is the extension point for a module-specific refusal. Do not add another boolean parameter to `CanInsertModule` for one module type.

## Public API

```csharp
public bool TryOffer(EntityUid user, EntityUid target, EntityUid item)
{
    if (!CanOffer(user, target, item))
        return false;

    DoOffer(user, target, item);
    return true;
}
```

`Can` does not write components. It may call `PopupEntity` to tell the user why, which is what `CanInsertModule` does when `user` is not null. `Do` is the only place that assigns `HandOfferComponent` and calls `Dirty`.

`Resolve(ent, ref ent.Comp)` is the null-component pattern on `Entity<T?>`. `TryUncuff` uses it before reading `CuffableComponent`.

## Logging

`ToPrettyString` is an `EntitySystem` helper. The cuff interrupt logs:

```csharp
_adminLog.Add(
    LogType.Action,
    LogImpact.Medium,
    $"{ToPrettyString(pusher):player} interrupted handcuff breakout of {ToPrettyString(ent):subject} with a push");
```

Admin logs are English. `SharedFishIpcModuleSystem` uses `Prototype(entity)` to compare entity prototypes when rejecting duplicates. That helper exists on `EntitySystem`. Do not invent a second prototype lookup.

## Hot path

`GridTileCollisionSystem` keeps `HashSet<EntityUid>` fields and a `PreventCollideEvent` subscription instead of rebuilding grid fixtures. `SpentCasingSystem` does not scan every casing in `Update`. It arms `TimedDespawnComponent` once. If you add an `Update`, bail out before component lookups when a tick counter says there is nothing to do.

## Related skills


- `ss14-anti-hallucination` — known false claims agents must not invent
- `ss14-skill-router` — symptom → skill entry map
- `ss14-pr-workflow` — PR body shape, Can* gates, CodeRabbit agree/decline templates
- `ss14-interaction-system` — HandOfferSystem.CanHandOff
- `ss14-bugfix-patterns` — durable fix shapes (cuffs, casings, modules)

## Antipatterns

- Business logic only inside the event handler, so a verb and a test cannot call it.
- `Can` decrementing ammo or removing a component.
- `[Dependency] EntityQuery<T>` on a UI class.
- Assigning an `EntityQuery<T>` field with `GetEntityQuery<T>()` in `Initialize()`.
- `AllEntityQuery` every tick.
- A Fish partial that changes the vanilla namespace.
- Subscribing in `ComponentStartup` instead of `Initialize`.
