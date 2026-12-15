---
name: ss14-pai
description: "PAISystem and the Fish Syndicate pAI shop. Use when a personal AI or its programs change."
type: knowledge
lifecycle: active
---

# pAI

`Content.Server/PAI/PAISystem.cs` is the base personal AI. Fish syndicate behavior is `Content.Server/_Fish/PAI/SyndicatePaiSystem.cs` and `SyndicatePaiSystem.AutoDispenser.cs`. The client is `Content.Client/_Fish/PAI/SyndicatePaiSystem.cs` and `SyndicatePaiBoundUserInterface.cs`.

PR #333 added the built-in module shop. PR #371 replaced #347 and landed the empty security database fix for the syndicate pAI. The security database on that pAI is supposed to be empty when the module opens. Do not point it at `SunriseCriminalRecordsSystem`.

PR #328 (medical suite and extra programs) was closed as a draft without merge. Do not add those programs because the draft described them.

A pAI is not an IPC. It does not use `FishIpcModuleHost`.

## Related skills

- `ss14-mind` — SharedMindSystem, objectives
- `ss14-ghost-roles` — GhostRoleSystem, forceghostrole
- `ss14-ipc-borg-modules` — FishIpcModuleHost maxModules:4 vs BorgModule

## Antipatterns

- Filling the syndicate security module from station criminal records. #371 emptied that database on purpose.
- Routing pAI UI through `ObrNadzorBoundUserInterface`. The pAI window is `SyndicatePaiBoundUserInterface`.
- Giving the pAI `FishIpc.drainPerSecond`. Different power model. Read `PAISystem` before adding a drain.
