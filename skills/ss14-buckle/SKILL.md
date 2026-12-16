---
name: ss14-buckle
description: "SharedBuckleSystem and how buckling interacts with hands and do-afters. Use when a chair, bed, or strap changes."
type: knowledge
lifecycle: active
---

# Buckle

Buckling straps entities into chairs/beds via `SharedBuckleSystem` partials (Buckle/Strap/Interaction). Do-after events `BuckleDoAfterEvent` / `UnbuckleDoAfterEvent` use the do-after system. HUD uses alert category `"Buckled"`.

## Timeless rules

1. **Buckle/unbuckle through `TryBuckle` / `TryUnbuckle` / `Unbuckle`** — honor attempt-event cancellation.
2. **Disable straps with `StrapSetEnabled`**, not by deleting strap components.
3. **Do not parent a mob under a chair** without the buckle systems.
4. **Buckle ≠ cryo insert ≠ mech entry** (`ss14-medical`, `ss14-mechs`).
5. **File name quirk:** events live in `BuckleDoafterEvent.cs` (lowercase `a` in `Doafter`); class names are `BuckleDoAfterEvent` / `UnbuckleDoAfterEvent`.

## How to re-verify

| Topic | Path / search |
| --- | --- |
| TryBuckle / Unbuckle | `Content.Shared/Buckle/SharedBuckleSystem.Buckle.cs` |
| Strap enable | `SharedBuckleSystem.Strap.cs` — `StrapSetEnabled` |
| Interaction / do-after start | `SharedBuckleSystem.Interaction.cs` |
| Event types | `Content.Shared/Buckle/BuckleDoafterEvent.cs` |
| Timing defaults | `BuckleComponent.Delay`, `BuckleComponent.UnbuckleDoafterTime`, `StrapComponent.BuckleDoafterTime` |
| Alert category | `BuckledAlertCategory` = `"Buckled"` |

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Buckle/SharedBuckleSystem.cs` | Root |
| `SharedBuckleSystem.Buckle.cs` | TryBuckle / Unbuckle |
| `SharedBuckleSystem.Strap.cs` | Strap enable |
| `SharedBuckleSystem.Interaction.cs` | Interaction |
| `Content.Shared/Buckle/Components/BuckleComponent.cs` | Buckle state + events |
| `BuckleDoafterEvent.cs` | Do-after events |
| `Content.Server/Buckle/Systems/BuckleSystem.cs` | Server |
| `Content.Shared/_Sunrise/Buckle/SharedBuckleSystem.Sunrise.cs` | Sunrise |

## Public API

```csharp
public static ProtoId<AlertCategoryPrototype> BuckledAlertCategory = "Buckled";
public bool IsBuckled(EntityUid uid, BuckleComponent? component = null)
public bool TryBuckle(EntityUid buckle, EntityUid? user, EntityUid strap, BuckleComponent? buckleComp = null, bool popup = true)
public bool TryUnbuckle(EntityUid buckleUid, /* ... */)
public bool TryUnbuckle(Entity<BuckleComponent?> buckle, EntityUid? user, bool popup)
public void Unbuckle(Entity<BuckleComponent?> buckle, EntityUid? user)
public bool CanUnbuckle(Entity<BuckleComponent?> buckle, EntityUid user, bool popup)
public void StrapSetEnabled(EntityUid strapUid, bool enabled, StrapComponent? strapComp = null)
```

Events: `StrapAttemptEvent`, `BuckleAttemptEvent`, `UnstrapAttemptEvent`, `UnbuckleAttemptEvent` (cancellable); `StrappedEvent`, `BuckledEvent`, `UnstrappedEvent`, `UnbuckledEvent`.

## Current snapshot (re-check DataFields)

Historically on master: `BuckleComponent.Delay` ≈ `0.25s`, `UnbuckleDoafterTime` ≈ `2s`, `StrapComponent.BuckleDoafterTime` ≈ `2f`. Re-read the components before asserting.

## Fish-specific notes

Cuff breakout move flags are independent (`ss14-doafter-system`). Mech entry is not buckle (`ss14-mechs`). Prefer `PopupEntity` when `popup: true` paths fire. Cryo/medical beds may add eject locks (`ss14-medical`).

## MUST

1. Buckle/unbuckle through `TryBuckle` / `TryUnbuckle` / `Unbuckle`.
2. Honor attempt-event cancellation.
3. Use `StrapSetEnabled` to disable straps instead of deleting strap comps.

## MUST NOT

1. Parenting a mob under a chair without buckle systems.
2. Using buckle as a substitute for cryo insert / mech entry.
3. Client-authoritative buckle that skips attempt events.

## Related skills


- `ss14-doafter-system` — buckle/unbuckle do-afters
- `ss14-medical` — beds / cryo
- `ss14-mechs` — entry ≠ buckle
- `ss14-alerts` — Buckled category
- `ss14-interaction-system` — interaction gates
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent buckle APIs

## Antipatterns

- Ignoring `CanUnbuckle` when adding forced eject verbs.
- Silent fails without popup when `popup: true` is expected.
