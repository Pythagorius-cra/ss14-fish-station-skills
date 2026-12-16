---
name: ss14-disposal
description: "Disposal units, tubes, holders, routers, and mailing. Use when trash chutes, disposal networks, or tube routing change."
type: knowledge
lifecycle: active
---

# Disposal

A disposal **unit** flushes entities into a **holder**, which travels **tubes** (entry, junction, router, tagger, mailing). Shared logic lives under `Content.Shared/Disposal`; server unit/holder impl under `Content.Server/Disposal`. Sunrise adds autoloader partials — do not confuse those with vanilla flush.

## Timeless rules

1. Flush via `SharedDisposalUnitSystem.TryFlush` / `TryTransfer` — not by teleporting entities into random tubes.
2. Engage / auto-engage through `SetEngage` / `ToggleEngage` / `AutomaticEngage`; recalculate timing with `RecalculateFlushTime`.
3. Tube next-direction comes from `DisposalTubeSystem` + `GetDisposalsNextDirectionEvent` — do not hardcode exit order in unit code.
4. Routers / taggers / mailing are separate systems (`DisposalRouterSystem`, `DisposalTaggerSystem`, `SharedMailingUnitSystem`) — a flush bug is not a reason to rewrite all of them.
5. Prefer `PopupEntity` for direction popups (`PopupDirections`) and unit fail feedback.
6. Sunrise `AutoLoaderSystem` is a partial on disposal unit namespace — re-read before editing flush.

## How to re-verify

| Piece | Path / search |
| --- | --- |
| Unit API | `Content.Shared/Disposal/Unit/SharedDisposalUnitSystem.cs` — `TryFlush`, `TryTransfer`, `CanFlush`, `EjectContents` |
| Server unit | `Content.Server/Disposal/Unit/DisposalUnitSystem.cs` |
| Holder | `SharedDisposalHolderSystem.cs`, `Content.Server/Disposal/Holder/DisposalHolderSystem.cs` |
| Tubes | `Content.Shared/Disposal/Tube/DisposalTubeSystem.cs` |
| Router / signal / tagger | `Disposal/Router`, `Disposal/SignalRouter`, `Disposal/Tagger` |
| Mailing | `Content.Shared/Disposal/Mailing/SharedMailingUnitSystem.cs` |
| Sunrise autoload | `Content.Server/_Sunrise/Disposal/Unit/AutoLoaderSystem.cs` |
| Cue | `rg TryFlush\|TryTransfer Content.Shared/Disposal` |

## Source of truth

| Path | Role |
| --- | --- |
| `SharedDisposalUnitSystem.cs` (+ Interactions / VisualsAndUi partials) | Flush / engage / UI |
| `DisposalUnitComponent.cs` | Unit state |
| `SharedDisposalHolderSystem.cs` / `DisposalHolderComponent.cs` | Travelling container |
| `DisposalTubeSystem.cs` / `DisposalTubeComponent.cs` | Network topology |
| `DisposalEntryComponent.cs` | Entry from unit into tubes |
| `DisposalRouterSystem.cs` / `DisposalTaggerSystem.cs` | Tagged routing |
| `DisposalSignalRouterSystem.cs` / `DisposalSignallerSystem.cs` | Device-link signals |
| `SharedMailingUnitSystem.cs` | Mailing destinations |
| `AutoLoaderSystem.cs` (Sunrise) | Autoload cycle into holder |

## Public API (shape — re-read signatures)

```csharp
public bool CanFlush(Entity<DisposalUnitComponent> ent)
public bool TryFlush(Entity<DisposalUnitComponent> ent)
public bool TryTransfer(Entity<DisposalUnitComponent> ent, Entity<DisposalTubeComponent> tube, IEnumerable<string>? tags = null)
public void EjectContents(Entity<DisposalUnitComponent> ent)
public void SetEngage(Entity<DisposalUnitComponent> ent, bool engaged)
public void ToggleEngage(Entity<DisposalUnitComponent> ent)
public void RecalculateFlushTime(Entity<DisposalUnitComponent> ent, bool reset = false)

// Tubes
public bool CanConnect(Entity<DisposalTubeComponent> ent, Direction direction)
public void SelectNextDirection(Entity<DisposalTubeComponent> ent, Direction[] exits, ref GetDisposalsNextDirectionEvent args)
```

## Procedures

1. **Flush** — ensure `CanFlush`, then `TryFlush` (creates/moves holder into entry tube).
2. **Eject** — `EjectContents` / `Remove` for stuck or cancelled flushes.
3. **Routing** — set tags on tagger; router consumes tags / signals (`ss14-device-linking` for signal routers).
4. **Mailing** — use mailing unit APIs, not a second flush path.
5. **Fail feedback** — `PopupDirections` / `PopupEntity`.

## MUST

1. Flush through `TryFlush` / `TryTransfer`.
2. Change tube exits via tube system + next-direction event.
3. Prefer `PopupEntity` for player-facing disposal fails.

## MUST NOT

1. Moving entities along disposal by setting `Transform` alone.
2. Merging router/tagger/mailing logic into the unit flush method.
3. Ignoring Sunrise autoloader partials when editing server unit/holder.

## Related skills


- `ss14-device-linking` — signal router / signaller
- `ss14-storage` — containers vs disposal holders
- `ss14-construction` — building tubes / units
- `ss14-mapping` — station disposal layouts
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent disposal APIs

## Antipatterns

- Assuming every tube exit is equally valid — use `CanConnect` / next-direction event.
- Treating mailing as “just another flush” without mailing destination state.
