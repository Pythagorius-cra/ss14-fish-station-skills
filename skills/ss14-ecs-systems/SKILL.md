---
name: ss14-ecs-systems
description: "Detailed EntitySystem architecture for SS14: lifecycle, events, queries, prediction, networking, partial classes, hot-path optimizations. Use when writing or reviewing systems."
type: knowledge
lifecycle: active
---

# EntitySystem — Full Guide (from Fish Station analysis)

## Lifecycle

```csharp
public sealed class MySystem : EntitySystem
{
    public override void Initialize()
    {
        base.Initialize();
        // Subscribe events, cache queries
    }

    public override void Shutdown()
    {
        base.Shutdown();
        // Cleanup (critical on client)
    }

    public override void Update(float frameTime)
    {
        base.Update(frameTime);
    }
}
```

## Dependency Injection

```csharp
[Dependency] private SharedTransformSystem _transform = default!;
[Dependency] private EntityQuery<TransformComponent> _xformQuery = default!;
```

Order of members (mandatory):
1. Dependencies
2. Constants / static readonly
3. Runtime cache
4. Initialize / Shutdown
5. Event handlers
6. Public API
7. Update / other
8. Helpers
9. Nested types

## Events

- Directed: `SubscribeLocalEvent<Comp, Event>(Handler)`
- Broadcast: `SubscribeLocalEvent<Event>(Handler)`
- Sorted: `before:`, `after:`
- Raise: `RaiseLocalEvent(uid, ref ev)` or broadcast

Common events: ComponentInit/Startup/Shutdown/Remove, InteractUsingEvent, etc.

## EntityQuery

Prefer `[Dependency] EntityQuery<T>` inside systems.
For commands/UI: use `IEntityManager.GetEntityQuery<T>()`.

Iteration:
```csharp
var query = EntityQueryEnumerator<CompA, CompB>();
while (query.MoveNext(out var uid, out var a, out var b)) { ... }
```

## Prediction & Networking

```csharp
if (!_timing.IsFirstTimePredicted) return;
if (_timing.ApplyingState) return;
if (IsClientSide(uid)) return;

if (_net.IsServer) { ... }
Dirty(uid, component);
```

## Shared / Server / Client Pattern

Put shared logic in `Content.Shared`. Override in Server/Client.

Use `partial class` for large systems:
- SharedMySystem.cs
- SharedMySystem.Actions.cs
- etc.

## Hot-path Rules (from real code)

- No LINQ in Update or frequent events.
- Precompute invariants outside loops.
- Put rarer component first in EntityQueryEnumerator.
- Early continue/return on cheap checks.
- Incremental counters instead of recalculating.

## Logging

English only, include prototype + name + context:
```csharp
Log.Warning("Failed on {Entity} (proto: {Proto})", ToPrettyString(uid), Prototype(uid)?.ID ?? "unknown");
```

## Public API Pattern

```csharp
public void SetSomething(Entity<MyComp?> ent, float value)
{
    if (!Resolve(ent, ref ent.Comp)) return;
    ent.Comp.Value = value;
    Dirty(ent);
    RaiseLocalEvent(ent, new ChangedEvent(value));
}
```

See existing .agents/skills/ss14-ecs-systems for more examples.
