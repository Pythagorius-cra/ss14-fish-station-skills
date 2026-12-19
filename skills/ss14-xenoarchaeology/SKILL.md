---
name: ss14-xenoarchaeology
description: "SharedXenoArtifactSystem graph and unlocks. Use when an artifact node, effect, or research trigger changes."
type: knowledge
lifecycle: active
---

# Xenoarchaeology

Artifacts are graph-driven via `SharedXenoArtifactSystem` (+ `.Graph`). Effects are `XAE*` systems; triggers are `XAT*` systems. Polymorph/EMP/temperature artifact effects call into those domains — do not reimplement them inside the artifact graph.

## Timeless rules

1. Suppress via `SetSuppressed`; unlock nodes via `SetNodeUnlocked` / graph helpers — do not write graph fields without Dirty/rebuild paths.
2. Implement new effects as `XAE*` systems and new triggers as `XAT*` — not one-off console UI hacks.
3. Call domain systems (polymorph / EMP / temperature) instead of copying their logic into artifact code.
4. Do not document closed `#350` analyzer points as artifact research income (`ss14-research`).
5. Prefer `PopupEntity` for analysis fails (obsolete `PopupClient` forbidden).

## How to re-verify

| Topic | Path / search |
| --- | --- |
| Artifact root | `Content.Shared/Xenoarchaeology/Artifact/SharedXenoArtifactSystem.cs` — `SetSuppressed` |
| Graph edges / nodes | `SharedXenoArtifactSystem.Graph.cs` — `AddEdge`, `AddNode`, predecessors |
| Unlock / durability / research value | `SharedXenoArtifactSystem.Node.cs` — `SetNodeUnlocked`, `GetResearchValue` |
| Effects / triggers | `Artifact/XAE/*.cs`, `Artifact/XAT/*.cs` |
| Server effects | `Content.Server/Xenoarchaeology/` — e.g. `XAEPolymorphSystem`, `XAEEmpInAreaSystem` |

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Xenoarchaeology/Artifact/SharedXenoArtifactSystem.cs` | Artifact API |
| `SharedXenoArtifactSystem.Graph.cs` | Graph partial |
| `Content.Shared/Xenoarchaeology/Artifact/XAE/*.cs` | Effect systems (`BaseXAESystem`, damage, knock, EMP, …) |
| `Content.Shared/Xenoarchaeology/Artifact/XAT/*.cs` | Trigger systems |
| Server xenoarchaeology under `Content.Server/Xenoarchaeology/` | Server effects (e.g. `XAEPolymorphSystem`, `XAEEmpInAreaSystem`) |

## Public API (shape — re-read signatures)

```csharp
public void SetSuppressed(Entity<XenoArtifactComponent> ent, bool val)
public void SetNodeUnlocked(Entity<XenoArtifactNodeComponent?> ent)
public void SetNodeUnlocked(Entity<XenoArtifactComponent> artifact, Entity<XenoArtifactNodeComponent> node)
public bool AddEdge(/* EntityUid or index overloads */)
public bool AddNode(/* ... */)
public bool RemoveNode(/* ... */)
public bool HasUnlockedPredecessor(Entity<XenoArtifactComponent> ent, EntityUid node)
public bool IsNodeActive(Entity<XenoArtifactComponent> ent, EntityUid node)
public List<Entity<XenoArtifactNodeComponent>> GetActiveNodes(Entity<XenoArtifactComponent> ent)
public int GetResearchValue(Entity<XenoArtifactNodeComponent> ent)
public void RebuildXenoArtifactMetaData(Entity<XenoArtifactComponent?> artifact)
```

Effect systems inherit `BaseXAESystem` patterns. Re-read Graph/Node partials before inventing unlock method names.

## Fish-specific notes

Research point income from artifacts is the real path — closed PR #350 analyzer points are **not** master (`ss14-research`). Polymorph artifact effect uses `PolymorphSystem` (`ss14-polymorph`). EMP-in-area uses `SharedEmpSystem` (`ss14-emp`).

## MUST

1. Suppress/activate through artifact APIs (`SetSuppressed` and graph helpers in the Graph partial).
2. Implement new effects as `XAE*` systems, new triggers as `XAT*`.
3. Call domain systems (polymorph/EMP/temp) instead of copying their logic.

## MUST NOT

1. Documenting closed #350 as artifact research income.
2. Unlocking nodes by writing graph fields without Dirty/events.
3. Client-authoritative node unlocks.

## Related skills


- `ss14-research` — tech / points
- `ss14-polymorph` — polymorph XAE
- `ss14-emp` — EMP XAE
- `ss14-temperature` — temperature XAE/XAT
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — closed PR claims

## Notes for agents

- Read `SharedXenoArtifactSystem.Graph.cs` before documenting unlock method names.
- Artifact research points are not closed PR #350 analyzer income (`ss14-research`).
- Cross-link `ss14-skill-router` when artifact bugs are misfiled under chemistry.

## Antipatterns

- Putting a one-off effect inside the analysis console UI.
- Mixing chemistry `ReactionPrototype` with artifact triggers.
- Using obsolete `PopupClient`; prefer `PopupEntity`.

## Cross-checks

- Route via `ss14-skill-router` when the symptom is ambiguous.
- Refuse invented APIs with `ss14-anti-hallucination`.
- Prefer `PopupEntity` over obsolete `PopupClient` in fail paths.
