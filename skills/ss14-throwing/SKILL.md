---
name: ss14-throwing
description: "ThrowingSystem.TryThrow, gun ejection, and Sunrise throw modifiers. Use when a thrown item or casing eject changes."
type: knowledge
lifecycle: active
---

# Throwing

`ThrowingSystem.TryThrow` launches entities. Gun casing ejection and spent casing despawn interact with throwing/physics but have dedicated gun/casing systems (`ss14-weapons-guns`). Gravity/weightless affects throw impulses (`ss14-gravity`).

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Throwing/ThrowingSystem.cs` | `TryThrow` |
| Thrower / thrown components under `Content.Shared/Throwing/` | Components |
| `SharedGunSystem` eject paths | Casing eject |
| Sunrise throw modifier systems if present | Modifiers |
| Physics throw events | Land / slip |

## Public API

```csharp
public bool TryThrow(/* primary overload */)
public bool TryThrow(EntityUid uid, /* direction/strength overloads */)
```

Read exact signatures in `ThrowingSystem.cs` before inventing parameter names. Gun systems call into throw/eject helpers for casings.

## Fish-specific notes

`FishCVars.CasingDespawnSeconds` is server-only — casing lifetime is not a throw API (`ss14-cvars-system`, `ss14-netcode-system`). Weightless thrower impulses subscribe via gravity affected comps (`ss14-gravity`). Prefer `PopupEntity` for throw fail feedback.

## MUST

1. Launch items with `TryThrow` overloads.
2. Keep casing eject on gun/casing systems; only use throw when those systems do.
3. Respect physics land events for damage/slip side effects.

## MUST NOT

1. Setting linear velocity manually and calling it a throw when `TryThrow` exists.
2. Networking casing despawn timestamps needlessly.
3. Client-authoritative mega-throws.

## Related skills

- `ss14-physics-system` — collide / land
- `ss14-weapons-guns` — casing eject
- `ss14-gravity` — weightless throw impulses
- `ss14-projectiles` — ≠ thrown items
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — verify TryThrow signatures

## Notes for agents

- `SharedGunSystem.EjectCartridge` uses `TryThrow` with a small speed (`5f`) after attach-to-grid — do not duplicate eject throw math.
- Land/slip damage belongs on throw land events / physics, not a second damage write in `TryThrow` callers.
- Cross-link `ss14-bugfix-patterns` when throw bugs overlap cuff/combat fixes.

## Antipatterns

- Throwing while buckled without checking interaction rules.
- Using obsolete `PopupClient`; prefer `PopupEntity`.

## Cross-checks

- Route via `ss14-skill-router` when the symptom is ambiguous.
- Refuse invented APIs with `ss14-anti-hallucination`.
- Prefer `PopupEntity` over obsolete `PopupClient` in fail paths.
