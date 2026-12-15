---
name: ss14-ui-hud
description: "Bound user interfaces, XAML, Fish CRT widgets, and EUI. Use when a window, hotbar, or server-driven UI state changes."
type: knowledge
lifecycle: active
---

# UI and HUD

A machine window is a bound user interface. Examples that exist:

- `Content.Client/Power/APC/ApcBoundUserInterface.cs`
- `Content.Client/_Fish/ObrNadzor/ObrNadzorBoundUserInterface.cs`
- `Content.Client/_Fish/ObrCall/ObrCallBoundUserInterface.cs`
- `Content.Client/_Fish/Research/UI/FishResearchWindow.xaml`
- `Content.Client/_Fish/Medical/Surgery/FishSurgeryWindow.xaml`
- `Content.Client/_Fish/HealthAnalyzer/UI/FishHealthAnalyzerControl.xaml`

XAML files have a `.xaml.cs` code-behind. Fish nadzor also has `ObrNadzorWindow.xaml.cs` and `ObrNadzorConfirmWindow.xaml.cs`. The server sends state. The client does not decide that a takeover succeeded. `TryStartTakeover` returns bool and then `RefreshUiState`.

`UserInterfaceSystem` is what `ApcSystem` injects to push `UpdateUIState`. `ActivatableUIRequiresPowerSystem` closes UIs when the APC receiver loses power. A window that stays open in a blackout is either on a receiver that is still powered or is not using that system.

## HUD widgets

Fish hotbar routing is `Content.Client/_Fish/UserInterface/Systems/Hotbar/Widgets/HotbarGui.FunctionalRouting.cs`. Ghost GUI changes are `Content.Client/_Fish/UserInterface/Systems/Ghost/Widgets/GhostGui.xaml.Fish.cs`.

CRT chrome is `Content.Client/_Fish/UserInterface/Crt/` (`FishCrtThemeScope`, `FishCrtPanel`, `FishCrtActionButton.xaml`, `FishCrtEffectRenderer`). It follows `fish.crt_theme_enabled` and `fish.crt_effects_enabled`. Those CVars are client archive flags. Do not replicate them.

Performance Guardian is an admin window: `Content.Client/_Fish/PerformanceGuardian/PerformanceGuardianUIController.cs` and `PerformanceGuardianWindow.xaml`. The launcher tab is `PerformanceGuardianLauncherTab.xaml`. It is not a player HUD.

## EUI

Full-screen admin or ghost UI that is not a machine BUI goes through `Content.Server/EUI/EuiManager.cs` and `Content.Client/Eui/EuiManager.cs`. `GhostRoleSystem.OpenEui` and `OpenMakeGhostRoleEui` are the ghost-role screens. `Content.Server/_Fish/DmArena/DmArenaKitEui.cs` is a Fish EUI. The cleanup test is `Content.IntegrationTests/Tests/Cleanup/EuiManagerTest.cs`. Close the EUI when the session ends. `GhostRoleSystem.CloseEui` is the paired call.

## Popups are not windows

`PopupEntity` is the floating text API. Do not build a XAML window for "you cannot pick up a spent casing". `SpentCasingSystem` uses a popup. Windows are for state the player edits.

## Related skills

- `ss14-actions` — AddAction / RemoveAction for ReleaseAction
- `ss14-obr-nadzor` — oversight console hub (#627)
- `ss14-netcode-system` — AutoNetworkedField, Dirty
- `ss14-graphics-system` — Appearance, Fish bloom/vision overlays
- `ss14-verbs` — AlternativeVerb / GetVerbsEvent

## Antipatterns

- Mutating the server from a XAML click without a BUI message. The nadzor buttons send messages. `ObrNadzorBoundUserInterface` is the client side.
- Asserting widget types inside `WaitPost`. UI reads belong in `WaitAssertion` after `RunTicksSync` when the state is predicted or networked. `FishResearchWindowTest` and `FishSurgeryWindowTest` are the existing window tests.
- Copying `PopupClient` into a new window. It is obsolete.
- Putting CRT scanlines into `FishBloomOverlay`. Bloom is the world overlay. CRT is the UI theme.
