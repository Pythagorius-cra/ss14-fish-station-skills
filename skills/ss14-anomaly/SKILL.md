---
name: ss14-anomaly
description: "AnomalySystem and its effect systems. Use when an anomaly pulse, vessel, or effect changes."
type: knowledge
lifecycle: active
---

# Anomalies

`Content.Server/Anomaly/AnomalySystem.cs` is partial: `AnomalySystem.Generator.cs`, `AnomalySystem.Vessel.cs`, `AnomalySystem.Commands.cs`. Shared logic is `Content.Shared/Anomaly/SharedAnomalySystem.cs`.

Effects are separate systems under `Content.Server/Anomaly/Effects/`, including `ExplosionAnomalySystem`, `GravityAnomalySystem`, `ElectricityAnomalySystem`, `GasProducerAnomalySystem`, `PuddleCreateAnomalySystem`, `PyroclasticAnomalySystem`, `ProjectileAnomalySystem`, `TechAnomalySystem`, and `TempAffectingAnomalySystem`. Shared effect types include `SharedGravityAnomalySystem` and `SharedTileAnomalySystem`.

A new effect is a new system subscribed to the anomaly pulse event, not a branch inside `AnomalySystem.cs`. Explosion effects call `ExplosionSystem.QueueExplosion` or the existing explosion anomaly system. Gravity effects go through the gravity anomaly system, not `SharedGravitySystem` alone, if the pulse is the anomaly.

This is not xenoarchaeology. Artifact nodes are `SharedXenoArtifactSystem`.

## Related skills

- `ss14-xenoarchaeology` — SharedXenoArtifactSystem
- `ss14-atmos-system` — AtmosphereSystem, vents, grid welding
- `ss14-research` — TechnologyDatabaseComponent

## Antipatterns

- Spawning every effect from `AnomalySystem.Vessel.cs`. The vessel partial is the vessel.
- Predicted client pulses. The server system is the authority. The client system is `Content.Client/Anomaly/AnomalySystem.cs`.
- Using a puddle anomaly to delete reagents from a beaker. `PuddleCreateAnomalySystem` creates puddles.
