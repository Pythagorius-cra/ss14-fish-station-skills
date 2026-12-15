---
name: ss14-xenoarchaeology
description: "SharedXenoArtifactSystem graph and unlocks. Use when an artifact node, effect, or research trigger changes."
type: knowledge
lifecycle: active
---

# Xenoarchaeology

`Content.Shared/Xenoarchaeology/Artifact/SharedXenoArtifactSystem.cs` is partial. Graph code is `SharedXenoArtifactSystem.Graph.cs`. Unlocks are `SharedXenoArtifactSystem.Unlock.cs`. Sunrise adds `SharedXenoArtifactSystem.Sunrise.cs`.

Effects and triggers live under `Content.Server/Xenoarchaeology/Artifact/XAE` and `XAT`. Examples that exist: `XAEChargeBatteryComponent`, `XATTemperatureSystem`, `XAETemperatureSystem`. A new effect is a component plus a system in `XAE`, not a branch in the graph partial.

Fish research UI does not replace the artifact graph. Points and unlocks stay on `SharedXenoArtifactSystem`. The closed PR #350 that wanted a destructive analyzer as a research source is not master. Do not add that analyzer inside `SharedXenoArtifactSystem.Unlock.cs` unless the file on master already has it.

`Content.Server/_Sunrise/Research/Artifact/Effects/RandomTransformation/ArtifactRandomTransformationSystem.Transformation.cs` was touched by the Performance Guardian PR. Read it before changing a transformation effect. It is Sunrise, not `_Fish`.

## Related skills

- `ss14-anomaly` — AnomalySystem
- `ss14-research` — TechnologyDatabaseComponent
- `ss14-construction` — constructionGraph, flatpacks

## Antipatterns

- Unlocking every node from a Fish admin command by writing the node list directly. Use the unlock partial.
- Spawning an artifact effect entity that is also a networked deletion during prediction.
- Treating `TechnologyDatabaseComponent` as the artifact graph. Research techs and artifact nodes are different prototypes.
