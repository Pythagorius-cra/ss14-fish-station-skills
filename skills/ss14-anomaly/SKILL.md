---
name: ss14-anomaly
description: "AnomalySystem and its effect systems. Use when an anomaly pulse, vessel, or effect changes."
type: knowledge
lifecycle: active
---

# Anomaly

Shared anomaly pulse/stability/severity APIs live on `SharedAnomalySystem`. Effect systems (gravity, tiles, inner body, entity) are separate shared/server pairs. Research points from anomalies are not the closed analyzer PR #350 (`ss14-research`).

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Anomaly/SharedAnomalySystem.cs` | Pulse / severity API |
| `Content.Shared/Anomaly/SharedAnomalyCoreSystem.cs` | Cores |
| `Content.Shared/Anomaly/SharedAnomalyScannerSystem.cs` | Scanner |
| `Content.Shared/Anomaly/AnomalySynchronizerSystem.cs` | Synchronizer |
| `Content.Shared/Anomaly/Effects/SharedGravityAnomalySystem.cs` | Gravity effect |
| `SharedTileAnomalySystem` / `SharedEntityAnomalySystem` / `SharedInnerBodyAnomalySystem` | Other effects |
| Server `Content.Server/Anomaly/` | Server anomaly + effects |

## Public API

From `SharedAnomalySystem`:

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

## Fish-specific notes

Inner-body anomalies interact with `ss14-body`. Gravity anomalies relate to `ss14-gravity` but still call anomaly APIs for pulse/severity. Do not document closed PR #350 destructive-analyzer points as anomaly research income.

## MUST

1. Change stability/severity/health through the Change* APIs.
2. Start/end supercritical via `StartSupercriticalEvent` / `DoAnomalySupercriticalEvent` / `EndAnomaly`.
3. Keep effect behavior in the matching effect system, not inside pulse math.

## MUST NOT

1. Writing `AnomalyComponent` fields without the Change* helpers (misses side effects).
2. Spawning cores by hand when `EndAnomaly(..., spawnCore: true)` already does it.
3. Claiming closed research-point analyzer PRs as merged.

## Related skills

- `ss14-research` — tech points / closed #350
- `ss14-gravity` — gravity anomaly effects
- `ss14-body` — inner-body anomaly
- `ss14-xenoarchaeology` — related science toys
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — closed PR claims

## Antipatterns

- Client-authoritative supercritical triggers.
- Mixing anomaly pulse timers with chemistry `minTemp`.
