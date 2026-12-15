---
name: ss14-ui-hud
description: "Bound user interfaces, XAML, Fish CRT widgets, and EUI. Use when a window, hotbar, or server-driven UI state changes."
type: knowledge
lifecycle: active
---

# UI and HUD

Machine windows are bound user interfaces (BUI). Full-screen admin/ghost flows use EUI. Popups (`PopupEntity`) are floating text — not windows. Server owns success of actions; client sends messages and renders state.

## Timeless rules

1. Mutate server state from BUI **messages**, then push UI state — never mutate the server from XAML click code alone.
2. Pair Open/Close for EUIs; close on session end (`ss14-ghost-roles` for ghost-role EUIs).
3. Use `PopupEntity` for simple deny text; windows for editable state (obsolete `PopupClient` forbidden).
4. CRT theme CVars are `fish.crt_*` on `FishCVars` (`CLIENTONLY | ARCHIVE`) — not world bloom overlays (`ss14-graphics-system`).
5. Performance Guardian CVars are `pg.*` on `FishCCVars` — not `fish.pg_*` (`ss14-cvars-system`, `ss14-performance-guardian`).

## How to re-verify

| Topic | Path / search |
| --- | --- |
| Example BUIs | APC, ObrNadzor, ObrCall, Fish research/surgery/analyzer client BUI/XAML |
| UI push helpers | `UpdateUIState` / `UpdateUserInterfaceState` call sites |
| Power-required UI | `ActivatableUIRequiresPowerSystem` |
| CRT widgets | `Content.Client/_Fish/UserInterface/Crt/` |
| Hotbar | `Content.Client/_Fish/UserInterface/Systems/Hotbar/` |
| EUI | `Content.Server/EUI/EuiManager.cs`, client EuiManager; `GhostRoleSystem` Open/Close |
| CRT CVars | `FishCVars` — `fish.crt_theme_enabled`, `fish.crt_effects_enabled` |
| PG CVars | `FishCCVars` — `pg.*` |

## Source of truth

| Path | Role |
| --- | --- |
| Example BUIs: APC, ObrNadzor, ObrCall, Fish research/surgery/analyzer | Client BUI/XAML |
| `UserInterfaceSystem` (injected by systems like APC) | Push UI state |
| `ActivatableUIRequiresPowerSystem` | Close on power loss |
| `Content.Client/_Fish/UserInterface/Crt/` | CRT theme widgets |
| `Content.Client/_Fish/UserInterface/Systems/Hotbar/` | Hotbar routing |
| Ghost GUI Fish partial | Ghost HUD |
| `Content.Server/EUI/EuiManager.cs` / client EuiManager | EUI |
| `GhostRoleSystem` Open/Close Eui | Ghost role screens |
| `Content.Server/_Fish/DmArena/DmArenaKitEui.cs` | Fish EUI |
| Performance Guardian client window | Admin UI |

## Public API

Patterns:

- Server systems call UI update helpers (e.g. APC `UpdateUIState`, research/lathe/holopad `UpdateUserInterfaceState` variants) after mutating state.
- Client BUI receives bound messages/state; must not decide takeover success locally (`TryStartTakeover` returns bool then `RefreshUiState` on nadzor).
- EUI: `OpenEui` / `CloseEui` / `OpenMakeGhostRoleEui` / `CloseMakeGhostRoleEui` (`ss14-ghost-roles`).
- Popups: `PopupEntity` (not obsolete `PopupClient`).

CRT CVars: `fish.crt_theme_enabled`, `fish.crt_effects_enabled` — `CLIENTONLY | ARCHIVE`, not replicated.

## Fish-specific notes

ObrNadzor / ObrCall / Fish research / surgery / health analyzer windows are the BUI examples. Performance Guardian window is admin-only (`ss14-performance-guardian`) — not player HUD. PG CVars are `pg.*` on `FishCCVars`, not `fish.pg_*`. Window tests: `FishResearchWindowTest`, `FishSurgeryWindowTest` — assert UI in `WaitAssertion` after ticks, not inside `WaitPost`.

## MUST

1. Mutate server state from BUI **messages**, then push state.
2. Pair Open/Close for EUIs; close on session end.
3. Use `PopupEntity` for simple deny text; windows for editable state.

## MUST NOT

1. Mutating the server from XAML click code without a BUI message.
2. Copying obsolete `PopupClient` into new UI.
3. Putting CRT scanlines into world bloom overlays.

## Related skills

- `ss14-actions` — hotbar actions
- `ss14-obr-nadzor` — nadzor BUI
- `ss14-netcode-system` — Dirty / networked state
- `ss14-graphics-system` — appearance / bloom
- `ss14-verbs` — context verbs
- `ss14-ghost-roles` — EUI open/close
- `ss14-cvars-system` — CRT / `pg.*`
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — popup obsolescence / CVar names

## Notes for agents

- Achievement CRT chrome uses UI CRT widgets — not bloom (`ss14-graphics-system`, `ss14-achievements`).
- Admin Performance Guardian window is not a player HUD (`ss14-performance-guardian`).
- Cross-link `ss14-cvars-system` for `fish.crt_*` vs `pg.*` naming.

## Antipatterns

- Windows that stay open through blackout without checking power-required UI systems.
- Asserting widget types inside `WaitPost`.
