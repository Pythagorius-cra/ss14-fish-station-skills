---
name: ss14-examine
description: "ExamineSystemShared range checks, ExaminedEvent text, and Fish examine subscribers. Use when hover-examine or a verb description changes."
type: knowledge
lifecycle: active
---

# Examine

`ExamineSystemShared` owns range checks and examine message aggregation. Subscribers add lines via `ExaminedEvent` (`PushText` / `PushMarkup` / groups). Verbs that only show info should still respect `CanExamine`.

## Timeless rules

1. Info-only verbs still honor `CanExamine` / range — do not bypass with a raw verb that always shows secrets.
2. Detail/secret lines gate on `IsInDetailsRange` (or the event’s equivalent), not on “client always knows”.
3. Fish visor **protection** is not examine text — do not confuse `VisorSystem` with `ExaminedEvent` subscribers.
4. Prefer `PopupEntity` for examine fails that need a popup (obsolete `PopupClient` / `PopupPredicted`).

## How to re-verify

| Piece | Path / search |
| --- | --- |
| Core API | `Content.Shared/Examine/ExamineSystemShared.cs` — `CanExamine`, `ExaminedEvent` |
| Groups | `ExamineSystemShared.Group.cs` |
| Fish subscribers | `rg ExaminedEvent Content.Shared/_Fish Content.Server/_Fish` |
| Cue | `rg public bool CanExamine Content.Shared/Examine` |

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Examine/ExamineSystemShared.cs` | `CanExamine`, ranges, `ExaminedEvent` |
| `ExamineSystemShared.Group.cs` | Grouped push helpers |
| `ExamineSystemMessages.cs` | Net messages |
| Server/Client | `Content.Server/Examine/ExamineSystem.cs`, `Content.Client/Examine/ExamineSystem.cs` |
| Mind examine flags | `SharedMindSystem` / mind examine helpers (`ss14-mind`) |
| Damage examine | `DamageExamineSystem` / `DamageExamineEvent` |

Re-find: `rg public bool CanExamine\|class ExaminedEvent Content.Shared/Examine`.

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

On `ExaminedEvent`: `GetTotalMessage`, `PushGroup`, `PushMessage`, `PushMarkup`, `PushText`, `AddMessage`, `AddMarkup`, `AddText`. `IsInDetailsRange` on the event gates secret/detail lines.

## Fish-specific examine (not visor protection)

Fish **visor** code (`Content.Server/_Fish/Clothing/VisorSystem.cs`, `VisorToggleSystem`) is **damage/overlay** when folded — it is not the examine pipeline. Examine subscribers that do exist:

| Subscriber | What it adds |
| --- | --- |
| `Content.Shared/_Fish/Clothing/ClothingMedalsSystem.cs` | Medal examine on clothing / wearer |
| `FishIpcModuleGrantSystem` wire-host path | Wire-interface module examine markup |
| Other `_Fish` systems | Grep `ExaminedEvent` under `Content.*/_Fish` before inventing a new channel |

Clothing/HUD vision modules belong with `ss14-clothing` / IPC modules — still contribute text through `ExaminedEvent`, not by bypassing range.

## Procedures

1. **Add examine text** — subscribe to `ExaminedEvent`; push markup; honor `args.IsInDetailsRange` for secrets.
2. **Gate details** — use `CanExamine` / `IsInDetailsRange` / `InRangeUnOccluded` before shipping sensitive data.
3. **Networked fields** — examine only shows Dirty/replicated state (`ss14-netcode-system`); do not invent client-only component fields.
4. **Fail popups** — `PopupEntity`, not obsolete `PopupClient`.

## MUST

1. Gate detailed examine with `CanExamine` / `IsInDetailsRange`.
2. Contribute text via examine events / Push* helpers.
3. Respect occlusion helpers.

## MUST NOT

1. Sending full entity dumps outside examine range.
2. Bypassing occlusion for “debug” examine in gameplay code.
3. Putting permanent world text where examine markup belongs.
4. Documenting `VisorSystem` as examine-text machinery.

## Related skills

- `ss14-clothing` — medals / visor gear (overlay ≠ examine)
- `ss14-verbs` — examine-related verbs
- `ss14-mind` — examine info flags
- `ss14-ui-hud` — tooltip presentation
- `ss14-netcode-system` — Dirty / replication for visible fields
- `ss14-ipc-borg-modules` — IPC module examine lines
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent examine APIs

## Antipatterns

- Client-only examine that invents non-networked fields.
- Using obsolete `PopupClient` instead of `PopupEntity`.
