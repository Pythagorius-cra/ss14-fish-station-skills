---
name: ss14-wires
description: "SharedWiresSystem and the IPC wire-interface module. Use when a hackable panel or wire layout changes."
type: knowledge
lifecycle: active
---

# Wires

Hackable panels use `SharedWiresSystem` / `WiresPanelComponent`. Door bolts and airlocks expose wire actions but bolts are still door APIs (`ss14-doors`). Fish IPC wire-interface module reports panel open state for examine — it is **not** an access level (`ss14-access`, `ss14-ipc-borg-modules`).

## Timeless rules

1. Open/toggle panels through `TogglePanel` / `CanTogglePanel` / `IsPanelOpen` — honor `AttemptChangePanelEvent`.
2. Open wire UI via `OpenUserInterface`; visibility via `ChangePanelVisibility`.
3. Bolt changes stay on door bolt APIs after wire actions (`ss14-doors`) — wires are not a second bolt system.
4. Fish IPC wire-interface examine is not an access tag change (`ss14-access`, `ss14-ipc-borg-modules`).
5. Prefer `PopupEntity` for panel/tool fails (obsolete `PopupClient` forbidden).

## How to re-verify

| Topic | Path / search |
| --- | --- |
| Panel / UI API | `Content.Shared/Wires/SharedWiresSystem.cs` |
| Panel component / attempt | `WiresPanelComponent`, `AttemptChangePanelEvent` |
| Door bolt wires | airlock/door wire actions → `SetBoltsDown` (`ss14-doors`) |
| IPC wire module | Fish IPC wire-interface prototypes/systems (`ss14-ipc-borg-modules`) |
| Underfloor | `ss14-subfloor` tray reveal |

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Wires/SharedWiresSystem.cs` | Panel / UI |
| Wires panel components under `Content.Shared/Wires/` | `WiresPanelComponent` |
| Door/airlock wire actions | Bolt wires etc. |
| Fish IPC wire module prototypes/systems | Examine helper |

## Public API

```csharp
public void OpenUserInterface(EntityUid uid, EntityUid actor)
public void OpenUserInterface(EntityUid uid, ICommonSession player)
public void ChangePanelVisibility(EntityUid uid, WiresPanelComponent component, bool visible)
public bool TogglePanel(EntityUid uid, WiresPanelComponent component, bool open, EntityUid? user = null)
public bool CanTogglePanel(Entity<WiresPanelComponent> ent, EntityUid? user)
public bool IsPanelOpen(Entity<WiresPanelComponent?> entity, EntityUid? tool = null)
```

`PanelOverrideEvent` can override panel behavior.

## Fish-specific notes

`FishIpcModuleWireInterface` examine text reports whether a panel is open — do not treat that module as granting access tags. Subfloor wires still need tray reveal (`ss14-subfloor`).

## MUST

1. Open/toggle panels through `TogglePanel` / `CanTogglePanel` / `IsPanelOpen`.
2. Open wire UI via `OpenUserInterface`.
3. Keep bolt changes on door bolt APIs after wire actions.

## MUST NOT

1. Using wire-module examine as an access change.
2. Leaving panels permanently open by writing component fields without `TogglePanel`.
3. Client-authoritative wire cutting.

## Related skills


- `ss14-doors` — bolts
- `ss14-access` — ≠ wire examine
- `ss14-ipc-borg-modules` — wire interface module
- `ss14-subfloor` — underfloor visibility
- `ss14-device-linking` — linked machines
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — access myths

## Notes for agents

- Bolt wire actions eventually call door bolt APIs (`SetBoltsDown` / friends).
- Subfloor conceal can block interactions until tray reveal (`ss14-subfloor`).
- Cross-link `ss14-access` so agents do not treat wire examine as access tags.

## Antipatterns

- Skipping `CanTogglePanel` and forcing open for gameplay.
- Using obsolete `PopupClient`; prefer `PopupEntity`.

## Cross-checks

- Route via `ss14-skill-router` when the symptom is ambiguous.
- Refuse invented APIs with `ss14-anti-hallucination`.
- Prefer `PopupEntity` over obsolete `PopupClient` in fail paths.
