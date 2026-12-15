---
name: ss14-paper
description: "PaperSystem and the nuke, traitor, and station-goal paper systems. Use when a written document or stamp changes."
type: knowledge
lifecycle: active
---

# Paper

`PaperSystem` owns written content and stamps. Nuke codes, traitor papers, and station goals are separate systems that call into paper content APIs — do not hardcode codes into prototypes as player-facing text (`ss14-nuke`).

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Paper/PaperSystem.cs` | Content / stamps |
| `Content.Shared/Paper/BlockWritingSystem.cs` | Block writing |
| `Content.Shared/Paper/EnvelopeSystem.cs` | Envelopes |
| `Content.Server/Nuke/NukeCodePaperSystem.cs` | Nuke codes on paper |
| Traitor / station-goal paper systems | Goal documents |

## Public API

```csharp
public bool TryStamp(Entity<PaperComponent> entity, StampDisplayInfo stampInfo, string spriteStampState)
public void CopyStamps(Entity<PaperComponent?> source, Entity<PaperComponent?> target)
public void SetContent(EntityUid entity, string content)
public void SetContent(Entity<PaperComponent> entity, string content)
```

Events: `PaperWriteEvent`, `PaperWriteAttemptEvent` (cancellable + `FailReason`), `PaperAfterWriteEvent`.

## Fish-specific notes

Localization of paper Loc strings follows Fish locale rules. Station-goal / CC paperwork may interact with Obr/CC consoles (`ss14-obr-nadzor`) but paper content still goes through `SetContent`.

## MUST

1. Mutate text via `SetContent`; stamps via `TryStamp` / `CopyStamps`.
2. Honor `PaperWriteAttemptEvent` cancellation.
3. Generate nuke codes with `NukeSystem.GenerateRandomNumberString` + paper systems, not hardcoded prototype strings.

## MUST NOT

1. Writing `PaperComponent` content fields without `SetContent` (misses UI/networking).
2. Hardcoding nuke codes in YAML as the live round code.
3. Client-authoritative stamp grants.

## Related skills

- `ss14-nuke` — code generation
- `ss14-game-rules` — goal/traitor papers
- `ss14-localization` — Loc strings
- `ss14-access` — stamped clearance ≠ access tags alone
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent paper APIs

## Notes for agents

- Stamp visuals need both `TryStamp` data and the sprite stamp state string.
- Traitor/station-goal generators should call `SetContent`, not mutate component fields in place.
- Cross-link `ss14-localization` for Loc ids on paper templates.

## Antipatterns

- Skipping `TryStamp` sprite state and wondering why the stamp visual is missing.
- Using obsolete `PopupClient` for write failures; prefer `PopupEntity`.

## Cross-checks

- Route via `ss14-skill-router` when the symptom is ambiguous.
- Refuse invented APIs with `ss14-anti-hallucination`.
- Prefer `PopupEntity` over obsolete `PopupClient` in fail paths.
