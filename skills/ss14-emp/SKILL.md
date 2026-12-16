---
name: ss14-emp
description: "SharedEmpSystem and the IPC EMP screen modifier. Use when an EMP pulse or EMP protection changes."
type: knowledge
lifecycle: active
---

# EMP

`SharedEmpSystem` applies area and per-entity EMP effects. IPC EMP protection uses modifier set `FishIpcEmpScreen` and Fish IPC EMP systems — not a second pulse API. Sunrise ships `EmpImmuneSystem` / `EmpImmuneComponent` under `_Sunrise/Emp/`.

## Timeless rules

1. **Apply EMP through `EmpPulse` / `TryEmpEffects` / `DoEmpEffects`** — do not invent a second pulse API for IPC.
2. **Resistance is `EmpResistanceComponent`** (and Sunrise `EmpImmune*` when present) — re-read those types before inventing immunity flags.
3. **IPC screen protection is a modifier set + Fish systems**, not a fork of `SharedEmpSystem`.
4. **Prefer `PopupEntity`** on EMP feedback; obsolete `PopupClient` is forbidden.
5. **Xenoarch EMP effects stay in artifact systems** (`XAEEmpInAreaSystem`) calling into Emp APIs.

## How to re-verify

| Topic | Path / search |
| --- | --- |
| Pulse API | `Content.Shared/Emp/SharedEmpSystem.cs` |
| Resistance | `EmpResistanceComponent.cs` |
| Sunrise immunity | `Content.Shared/_Sunrise/Emp/EmpImmuneSystem.cs` |
| Fish IPC EMP | `Content.Server/_Fish/Ipc/FishIpcEmpSystem.cs` |
| Fish vulnerable | `Content.Server/_Fish/Emp/EmpVulnerableSystem.cs` |
| Modifier set | `Resources/Prototypes/_Fish/Ipc/Damage/modifier_sets.yml` — `FishIpcEmpScreen` |

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Emp/SharedEmpSystem.cs` | Pulse / effects API |
| `Content.Shared/Emp/EmpDisabledComponent.cs` | Disabled until |
| `Content.Shared/Emp/EmpResistanceComponent.cs` | Strength/duration multipliers |
| `Content.Server/Emp/EmpSystem.cs` | Server EMP |
| `Content.Server/_Fish/Ipc/FishIpcEmpSystem.cs` | Fish IPC EMP |
| `Content.Server/_Fish/Emp/EmpVulnerableSystem.cs` | Fish vulnerable path |
| `Content.Shared/_Sunrise/Emp/EmpImmuneSystem.cs` | Sunrise immunity |
| `Content.Server/Xenoarchaeology/Artifact/XAE/XAEEmpInAreaSystem.cs` | Artifact EMP |
| `Resources/Prototypes/_Fish/Ipc/Damage/modifier_sets.yml` | `FishIpcEmpScreen` |

## Public API

```csharp
public void EmpPulse(MapCoordinates mapCoordinates, float range, float energyConsumption, TimeSpan duration, EntityUid? user = null)
public void EmpPulse(EntityCoordinates coordinates, float range, float energyConsumption, TimeSpan duration, EntityUid? user = null, bool predicted = true)
public bool TryEmpEffects(EntityUid uid, float energyConsumption, TimeSpan duration, EntityUid? user = null)
public bool DoEmpEffects(EntityUid uid, float energyConsumption, TimeSpan duration, EntityUid? user = null)
```

Constants: `EmpPulseEffectPrototype` = `"EffectEmpPulse"`, `EmpDisabledEffectPrototype` = `"EffectEmpDisabled"`, `EmpSound` lightning bolt path.
Events: `EmpAttemptEvent`, `EmpPulseEvent`, `EmpDisabledRemovedEvent`.
`EmpResistanceComponent`: `StrengthMultiplier`, `DurationMultiplier` (default `1f`).

## Fish-specific notes

IPC EMP screen uses `FishIpcEmpScreen` (`ss14-ipc-borg-modules`, `ss14-medical`). Do not “fix” IPC EMP by deleting battery comps. Artifact area EMP goes through `XAEEmpInAreaSystem`.

## MUST

1. Fire pulses via `EmpPulse`; apply per-entity via `TryEmpEffects` / `DoEmpEffects`.
2. Honor `EmpAttemptEvent` cancellation and resistance multipliers.
3. Keep IPC EMP mitigation on Fish IPC / modifier-set paths.

## MUST NOT

1. Inventing a parallel EMP disable bool outside `EmpDisabledComponent`.
2. Client-authoritative permanent disable without duration.
3. Confusing chemistry reactions with EMP pulses.

## Related skills


- `ss14-ipc-borg-modules` — IPC EMP screen / modules
- `ss14-power-apc` — powered devices disabled by EMP
- `ss14-xenoarchaeology` — artifact EMP effects
- `ss14-medical` — damage modifiers
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent EMP APIs

## Notes for agents

- `EmpPulseEvent` reports `Affected` / `Disabled` — listen instead of re-deriving from components alone.
- Resistance multipliers stack on strength and duration separately.
- Cross-link `ss14-power-apc` when EMP “breaks” APCs incorrectly.

## Antipatterns

- Skipping `TryEmpEffects` and manually adding `EmpDisabledComponent` without events.
- Using obsolete `PopupClient` for EMP feedback; prefer `PopupEntity`.
- Applying EMP only on client prediction as the lasting authority.
