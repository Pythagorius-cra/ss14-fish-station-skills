---
name: ss14-throwing
description: "ThrowingSystem.TryThrow, gun ejection, and Sunrise throw modifiers. Use when a thrown item or casing eject changes."
type: knowledge
lifecycle: active
---

# Throwing

`ThrowingSystem.TryThrow` launches entities. Gun casing ejection and spent casing despawn interact with throwing/physics but have dedicated gun/casing systems (`ss14-weapons-guns`). Gravity/weightless affects throw impulses (`ss14-gravity`).

## Timeless rules

1. Launch items with `TryThrow` overloads — do not set `LinearVelocity` and call it a throw when `TryThrow` exists.
2. Keep casing eject throw math on gun/casing systems (`SharedGunSystem.EjectCartridge`) — do not duplicate outside.
3. Casing despawn CVar (`fish.casing_despawn_seconds` on `FishCVars`) is **not** a throw knob (`ss14-cvars-system`, `ss14-weapons-guns`).
4. Respect Sunrise size/biocode modifiers inside the throw path; land/slip damage belongs on land / `StopThrowEvent` subscribers.
5. Prefer `PopupEntity` for throw fails (obsolete `PopupClient` forbidden).

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Throwing/ThrowingSystem.cs` | Core `TryThrow` overloads |
| `Content.Shared/_Sunrise/Throwing/ThrowingSystem.Modifiers.cs` | Partial: size/biocode speed modifiers |
| `Content.Server/_Sunrise/Throwing/Systems/SunriseThrownItemDamageSystem.cs` | Land/stop-throw damage hooks |
| Thrower / thrown components | Under `Content.Shared/Throwing/` |
| Gun eject | `SharedGunSystem.EjectCartridge` → `TryThrow` (~speed `5f`) |

Re-find signatures: `rg public bool TryThrow Content.Shared/Throwing/ThrowingSystem.cs`. Do not invent parameter names.

## Public API (core overloads)

```csharp
public bool TryThrow(EntityUid uid, EntityCoordinates coordinates, float baseThrowSpeed = 10.0f, EntityUid? user = null, /* pushback, friction, compensateFriction, recoil, animated, playSound, doSpin, unanchor */)
public bool TryThrow(EntityUid uid, Vector2 direction, float baseThrowSpeed = 10.0f, EntityUid? user = null, /* same options */)
public bool TryThrow(EntityUid uid, Vector2 direction, PhysicsComponent physics, TransformComponent transform, float baseThrowSpeed = 10.0f, EntityUid? user = null, /* same options */)
```

Defaults of note: `baseThrowSpeed` 10; `ThrowingUnanchorStrength` controls optional unanchor. Returns false for non-physics, non-positive speed, or invalid direction.

Sunrise partial `TryApplySunriseThrowModifiers` may cancel biocode throws and scale speed down for heavy item sizes (`ItemComponent.Size` weight > 4). Land/slip damage belongs on throw land / `StopThrowEvent` subscribers — not a second damage write inside every `TryThrow` caller.

## Procedures

1. **Launch an item** — call `TryThrow` with coordinates or direction; let modifiers/partials run.
2. **Casing eject** — stay on gun/casing systems; they already call `TryThrow` after attach-to-grid (`ss14-weapons-guns`). Do not duplicate eject throw math.
3. **Casing lifetime** — `fish.casing_despawn_seconds` / `SpentCasingSystem` is **not** a throw API (`ss14-cvars-system`).
4. **Weightless impulses** — respect gravity-affected thrower paths (`ss14-gravity`).
5. **Fail feedback** — `PopupEntity`, not obsolete `PopupClient`.

## MUST

1. Launch items with `TryThrow` overloads.
2. Keep casing eject on gun/casing systems when those systems already throw.
3. Respect physics land / stop-throw events for damage/slip side effects.

## MUST NOT

1. Setting linear velocity manually and calling it a throw when `TryThrow` exists.
2. Networking casing despawn timestamps needlessly.
3. Client-authoritative mega-throws.
4. Throwing while buckled without checking interaction rules.

## How to re-verify

| Concern | Search |
| --- | --- |
| Overloads | `rg "public bool TryThrow" Content.Shared/Throwing/ThrowingSystem.cs` |
| Sunrise modifiers | `Content.Shared/_Sunrise/Throwing/ThrowingSystem.Modifiers.cs` |
| Gun eject throw | `rg TryThrow Content.Shared/Weapons/Ranged/Systems/SharedGunSystem.cs` |
| Casing lifetime | `fish.casing_despawn_seconds` on `FishCVars` — not a throw knob |

Thrown items ≠ projectiles (`ss14-projectiles`).

## Invariants

- No physics component / invalid direction / non-positive speed → `TryThrow` returns false.
- Sunrise size/biocode modifiers run inside the throw path — callers should not re-scale ad hoc unless intentional.
- Casing despawn CVar is owned by spent-casing systems, not throwing.

## Related skills

- `ss14-physics-system` — collide / land
- `ss14-weapons-guns` — casing eject
- `ss14-gravity` — weightless throw impulses
- `ss14-projectiles` — ≠ thrown items
- `ss14-cvars-system` — casing despawn CVar
- `ss14-bugfix-patterns` — overlaps with cuff/combat fixes
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — verify TryThrow signatures

## Antipatterns

- Using obsolete `PopupClient`.
- Duplicating `EjectCartridge` throw speed/offset outside `SharedGunSystem`.
