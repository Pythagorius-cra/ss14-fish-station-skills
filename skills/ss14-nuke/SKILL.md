---
name: ss14-nuke
description: "NukeSystem and nuke-ops rule data. Use when the nuclear operative gamemode or the nuke itself changes."
type: knowledge
lifecycle: active
---

# Nuke

`Content.Server/Nuke/NukeSystem.cs` is the device. Nuke-ops rules and prototypes live under `Content.Server/NukeOps` and `Content.Shared/NukeOps`, plus `Resources/Prototypes/Roles/Antags/nukeops.yml`. PR #683's file list touches `nukeops.yml` and is not merged. Read the file on master before adding an IPC battery to that preset.

The nuke is not `ExplosionSystem` by itself. `QueueExplosion` is the tile explosion queue. The nuke system decides when the round ends. Do not call `QueueExplosion` from a button and also arm the nuke.

Antag assignment still goes through `AntagSelectionSystem`. A custom Fish nuke-ops kit belongs in `_Fish` prototypes and a partial, with `Fish-start` only if `nukeops.yml` itself must change.

## Related skills

- `ss14-game-rules` — GameTicker, antag selection
- `ss14-paper` — PaperSystem, nuke/traitor codes
- `ss14-explosions` — QueueExplosion

## Antipatterns

- Ending the round from the explosion event. `GameTicker` and the nuke system own the outcome.
- Giving every IPC `FishIpcModuleEmpScreen` because nuke-ops might EMP. That grant is the unmerged PR.
- Treating the nuke disk as an access tag. Access is `AccessReaderSystem`. The disk is the nuke system's item.
