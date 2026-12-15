---
name: ss14-paper
description: "PaperSystem and the nuke, traitor, and station-goal paper systems. Use when a written document or stamp changes."
type: knowledge
lifecycle: active
---

# Paper

`PaperSystem` owns written content and stamps. Nuke codes, traitor papers, and station goals are separate systems that call into paper content APIs — do not hardcode codes into prototypes as player-facing text (`ss14-nuke`).

## Timeless rules

1. Mutate text via `SetContent`; stamps via `TryStamp` / `CopyStamps`.
2. Honor `PaperWriteAttemptEvent` cancellation.
3. Generate nuke codes with `NukeSystem.GenerateRandomNumberString` + paper systems — not hardcoded live codes in YAML.
4. Stamp visuals need both stamp data and the sprite stamp state string.
5. Prefer `PopupEntity` for write failures.

## How to re-verify

| Piece | Path / search |
| --- | --- |
| Content / stamps | `Content.Shared/Paper/PaperSystem.cs` |
| Block writing / envelopes | `BlockWritingSystem.cs`, `EnvelopeSystem.cs` |
| Nuke codes | `Content.Server/Nuke/NukeCodePaperSystem.cs` |
| Traitor codes | `Content.Server/Traitor/Systems/TraitorCodePaperSystem.cs` |
| Station goals | `Content.Server/_Sunrise/StationGoal/StationGoalPaperSystem.cs` |
| Events | `PaperWriteEvent`, `PaperWriteAttemptEvent`, `PaperAfterWriteEvent` |
| Locale | `rg StationGoal\|paper Resources/Locale -g '*.ftl'` |

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Paper/PaperSystem.cs` | `SetContent`, stamps, write events |
| `PaperComponent.cs` / `StampComponent.cs` | Content + stamp data |
| `BlockWritingSystem.cs` | Cancels `PaperWriteAttemptEvent` |
| `EnvelopeSystem.cs` | Envelope open/seal flows |
| `NukeCodePaperSystem.cs` | Round nuke code → paper |
| `TraitorCodePaperSystem.cs` | Traitor code paper |
| `StationGoalPaperSystem.cs` | Sunrise station goals |

## Public API (shape — re-read signatures)

```csharp
public bool TryStamp(Entity<PaperComponent> entity, StampDisplayInfo stampInfo, string spriteStampState)
public void CopyStamps(Entity<PaperComponent?> source, Entity<PaperComponent?> target)
public void SetContent(EntityUid entity, string content)
public void SetContent(Entity<PaperComponent> entity, string content)
```

Events: `PaperWriteEvent`, `PaperWriteAttemptEvent` (cancellable + `FailReason`), `PaperAfterWriteEvent`.

## Procedures

1. **Write** — raise/honor `PaperWriteAttemptEvent`; on success `SetContent`; then `PaperAfterWriteEvent` subscribers may activate.
2. **Stamp** — `TryStamp` with both `StampDisplayInfo` and `spriteStampState`; copy with `CopyStamps` when duplicating.
3. **Nuke / traitor / goals** — generate text in those systems, then push into paper via `SetContent` — never bake live codes into YAML.
4. **Blocked writing** — `BlockWritingComponent` cancels attempts; surface `FailReason` with `PopupEntity`.
5. **UI** — paper BUI messages mutate through server handlers, not client-authoritative content writes (`ss14-ui-hud`).

## MUST

1. `SetContent` / stamp APIs for mutations.
2. Honor write-attempt cancellation.
3. Random nuke codes via nuke + paper systems.

## MUST NOT

1. Writing `PaperComponent` content fields without `SetContent` (misses UI/networking).
2. Hardcoding nuke codes in YAML as the live round code.
3. Client-authoritative stamp grants.

## Related skills

- `ss14-nuke` — code generation
- `ss14-game-rules` — goal/traitor papers
- `ss14-localization` — Loc strings
- `ss14-access` — stamped clearance ≠ access tags alone
- `ss14-obr-nadzor` — CC paperwork interactions if any
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent paper APIs

## Antipatterns

- Skipping `TryStamp` sprite state and wondering why the stamp visual is missing.
