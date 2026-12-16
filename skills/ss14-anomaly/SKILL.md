---
name: ss14-anomaly
description: "AnomalySystem and its effect systems. Use when an anomaly pulse, vessel, or effect changes."
type: knowledge
lifecycle: active
---

# Anomaly

Shared pulse/stability/severity APIs live on `SharedAnomalySystem`. Effect systems (gravity, tiles, entity, inner body, …) are separate shared/server pairs. Server orchestration is `AnomalySystem` (+ vessel/generator/commands partials). Research points from anomalies are **not** the closed analyzer PR `#350` (`ss14-research`).

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Anomaly/SharedAnomalySystem.cs` | Pulse / severity / health / supercritical / spawn points |
| `SharedAnomalyCoreSystem`, `SharedAnomalyScannerSystem`, `AnomalySynchronizerSystem` | Cores, scanner, sync |
| `Content.Shared/Anomaly/Effects/` | `SharedGravityAnomalySystem`, tile/entity/inner-body shared effects |
| `Content.Server/Anomaly/AnomalySystem.cs` (+ `.Vessel`, `.Generator`, `.Commands`) | Server anomaly |
| `Content.Server/Anomaly/Effects/` | Server effect implementations |

Re-find: `rg public void DoAnomalyPulse\|ChangeAnomalySeverity Content.Shared/Anomaly`.

## Public API (`SharedAnomalySystem`)

```csharp
public void DoAnomalyPulse(EntityUid uid, AnomalyComponent? component = null)
public void RefreshPulseTimer(EntityUid uid, AnomalyComponent? component = null)
public void StartSupercriticalEvent(Entity<AnomalyComponent?> ent)
public void DoAnomalySupercriticalEvent(EntityUid uid, AnomalyComponent? component = null)
public void EndAnomaly(EntityUid uid, AnomalyComponent? component = null, bool supercritical = false, bool spawnCore = true, bool logged = false)
public void ChangeAnomalyStability(EntityUid uid, float change, AnomalyComponent? component = null)
public void ChangeAnomalySeverity(EntityUid uid, float change, AnomalyComponent? component = null)
public void ChangeAnomalyHealth(EntityUid uid, float change, AnomalyComponent? component = null)
public TimeSpan GetPulseLength(AnomalyComponent component)
public List<TileRef>? GetSpawningPoints(EntityUid uid, float stability, float severity, AnomalySpawnSettings settings, float powerModifier = 1f)
public bool TryGetStabilityVisual(Entity<AnomalyComponent?> ent, out AnomalyStabilityVisuals? visual)
public AnomalyStabilityVisuals GetStabilityVisualOrStable(Entity<AnomalyComponent?> ent)
```

## Procedures

1. **Tune pulse/severity/health** — always through `Change*` / `DoAnomalyPulse` / supercritical helpers so side effects (visuals, timers, events) fire.
2. **New effect behavior** — add or extend the matching effect system under `Effects/`; keep pulse math in `SharedAnomalySystem`.
3. **End / core spawn** — prefer `EndAnomaly(..., spawnCore: true)` over hand-spawning cores.
4. **Inner-body / gravity** — compose with `ss14-body` / `ss14-gravity` consumers, but still mutate anomaly state via anomaly APIs.
5. **Research income** — do not document closed `#350` destructive-analyzer points as anomaly research.

## MUST

1. Change stability/severity/health through the Change* APIs.
2. Start/end supercritical via the dedicated helpers.
3. Keep effect behavior in the matching effect system.

## MUST NOT

1. Writing `AnomalyComponent` fields without Change* helpers.
2. Spawning cores by hand when `EndAnomaly` already would.
3. Client-authoritative supercritical triggers.
4. Claiming closed research-point analyzer PRs as merged.

## How to re-verify

1. `rg "public void (DoAnomalyPulse|ChangeAnomaly|EndAnomaly|StartSupercritical)" Content.Shared/Anomaly/SharedAnomalySystem.cs`
2. List effect systems under `Content.Shared/Anomaly/Effects/` and `Content.Server/Anomaly/Effects/`.
3. Vessel/generator entry points: `AnomalySystem.Vessel.cs` / `.Generator.cs` partials.
4. Do not cite closed research PR `#350` as anomaly point income — check `ss14-research` / anti-hallucination.

## Invariants

- Component field writes without Change*/pulse helpers skip visuals and events.
- Effect systems own effect behavior; shared anomaly owns pulse/severity/health.
- `EndAnomaly` owns normal core spawn unless callers intentionally pass `spawnCore: false`.

## Related skills


- `ss14-research` — tech points / closed #350
- `ss14-gravity` — gravity anomaly effects
- `ss14-body` — inner-body anomaly
- `ss14-xenoarchaeology` — related science toys
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — closed PR claims

## Antipatterns

- Mixing anomaly pulse timers with chemistry `minTemp`.
- Putting vessel/generator logic into a random effect system (use `AnomalySystem` partials).
