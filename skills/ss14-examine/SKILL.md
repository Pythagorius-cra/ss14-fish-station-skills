---
name: ss14-examine
description: "ExamineSystemShared and Fish visor examine text. Use when hover-examine or a verb description changes."
type: knowledge
lifecycle: active
---

# Examine

`ExamineSystemShared` owns range checks and examine message aggregation (`PushText` / `PushMarkup` / groups). Verbs that only show info should still respect `CanExamine`. Fish visors may add examine text — keep that on clothing/visor systems, not by bypassing range.

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Examine/ExamineSystemShared.cs` | CanExamine / messages |
| `Content.Shared/Examine/ExamineSystemShared.Group.cs` | Groups |
| `Content.Shared/Examine/ExamineSystemMessages.cs` | Net messages |
| Clothing / Fish visor systems | Extra examine lines |
| Callers across shared systems | `ExaminedEvent` subscribers |

## Public API

```csharp
public abstract void SendExamineTooltip(EntityUid player, /* ... */)
public bool IsInDetailsRange(EntityUid examiner, EntityUid entity)
public bool CanExamine(EntityUid examiner, EntityUid examined)
public virtual bool CanExamine(EntityUid examiner, /* coordinates overload */)
public float GetExaminerRange(EntityUid examiner, MobStateComponent? mobState = null)
public bool IsOccluded(EntityUid uid)
public bool InRangeUnOccluded(/* several overloads */)
public FormattedMessage GetExamineText(EntityUid entity, EntityUid? examiner)
```

On the examine message builder: `GetTotalMessage`, `PushGroup`, `PushMessage`, `PushMarkup`, `PushText`, `AddMessage`, `AddMarkup`, `AddText`.

## Fish-specific notes

Visor overlays that change examine belong with clothing/examine subscribers (`ss14-clothing`). Mind examine info uses `SharedMindSystem.SetExamineInfo` (`ss14-mind`). Prefer `PopupEntity` for fail popups, not obsolete `PopupClient`.

## MUST

1. Gate detailed examine with `CanExamine` / `IsInDetailsRange`.
2. Contribute text via examine events / Push* helpers, not by replacing the whole tooltip ad-hoc on the client.
3. Respect occlusion helpers (`InRangeUnOccluded`).

## MUST NOT

1. Sending full entity dumps to clients outside examine range.
2. Bypassing occlusion for “debug” examine in gameplay code.
3. Putting permanent world text where examine markup belongs.

## Related skills

- `ss14-clothing` — visors
- `ss14-verbs` — examine-related verbs
- `ss14-mind` — examine info flags
- `ss14-ui-hud` — tooltip presentation
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent examine APIs

## Notes for agents

- Details range differs from basic examine range — use `IsInDetailsRange` when showing secrets.
- Networked fields missing `Dirty` will not appear in examine (`ss14-netcode-system`).
- Cross-link `ss14-clothing` for Fish visor examine lines.

## Antipatterns

- Client-only examine that invents component fields not networked (`ss14-netcode-system`).
- Using obsolete `PopupClient` instead of `PopupEntity`.
