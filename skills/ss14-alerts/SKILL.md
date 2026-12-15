---
name: ss14-alerts
description: "AlertsSystem and alert-level prototypes, including FishNadzor. Use when a HUD alert icon or station alert level changes."
type: knowledge
lifecycle: active
---

# Alerts

HUD alert icons are `Content.Shared/Alert/AlertsSystem.cs`, `Content.Server/Alert/ServerAlertsSystem.cs`, and `Content.Client/Alerts/ClientAlertsSystem.cs`. Those are the icons on the player, not the station code level.

Station alert levels are the communications console and `AlertLevelSystem`. ObrNadzor calls `_alertLevel.TrySetAdditionalLevel` and `_alertLevel.IsLevelActive`. The level id is `ObrNadzorConsoleComponent.OversightAlertLevel`. Prototypes are `Resources/Prototypes/_Fish/ObrNadzor/alert_levels.yml` and the edited `Resources/Prototypes/Entities/Stations/alert_levels.yml`. Locale keys include `alert-level-fish-nadzor-code-announcement` in `Resources/Locale/en-US/_strings/_fish/alert-levels/alert-levels.ftl` and `ru-RU`.

`FishNadzor` is not selectable. `TrySetAdditionalLevel` needs `force: true`. `playSound` and `announce` are false because the sound and the text are sent by `ObrNadzorSystem.Blackout`. See `ss14-announcements-system`.

Fish also has `Content.Client/_Fish/Communications/UI/Widgets/AlertLevelControls.Fish.cs` for the communications console widget.

## Related skills

- `ss14-announcements-system` — ObrNadzor sound vs TTS-off radio text
- `ss14-obr-nadzor` — oversight console hub (#627)
- `ss14-status-effects` — StatusEffectsSystem / StatusEffectNew
- `ss14-ui-hud` — BUI, XAML, EUI

## Antipatterns

- Showing the nadzor code as a mob `AlertsSystem` icon only. The station level is the alert-level prototype.
- Setting the level with `announce: true` and also sending the radio message.
- Adding the level without `selectable: false` and then forgetting `force`, or the reverse. The code comment says the prototype is not selectable and the call passes `force: true`.
