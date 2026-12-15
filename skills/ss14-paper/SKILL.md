---
name: ss14-paper
description: "PaperSystem and the nuke, traitor, and station-goal paper systems. Use when a written document or stamp changes."
type: knowledge
lifecycle: active
---

# Paper

`Content.Shared/Paper/PaperSystem.cs` is the document. Sunrise adds `PaperSystem.Sunrise.cs`. Specialized papers:

- `Content.Server/Nuke/NukeCodePaperSystem.cs`
- `Content.Server/Traitor/Systems/TraitorCodePaperSystem.cs`
- `Content.Server/_Sunrise/StationGoal/StationGoalPaperSystem.cs`

A nuke code is not a criminal record and not a corporate-law article. Law articles are `corplaw.yml`. Paper is the item the player reads.

Stamps and text that players see need FTL or the paper content field the system already stores. Do not put the nuke code in a locale file if the code is generated per round. `NukeCodePaperSystem` owns that generation.

PR #652 (stapler and multi-page bundles) is open. Do not document a stapler component as master.

## Related skills

- `ss14-nuke` — NukeSystem
- `ss14-game-rules` — GameTicker, antag selection
- `ss14-ui-hud` — BUI, XAML, EUI

## Antipatterns

- Writing the nuke code into `fish_achievement_progress`.
- Using `DispatchServerAnnouncement` for a paper the player must pick up.
- Editing `PaperSystem.cs` for a Fish stamp. Add a partial or a component under `_Fish`.
