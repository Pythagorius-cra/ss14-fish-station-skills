---
name: ss14-announcements-system
description: "Station announcements, alert-level text, and how Fish oversight may split custom sound vs radio text vs TTS. Use when a global message or alert sound is added. Re-verify ObrNadzor flags on the target SHA."
type: knowledge
lifecycle: active
---

# Announcements

There is no single `AnnouncementSystem` on this fork. Station text goes through chat managers and alert-level APIs. ObrNadzor is the Fish reference for “custom sting + radio text, TTS off” **when that is still what the tree does** — re-read ObrNadzor before treating it as eternal.

## Two channels (do not conflate)

| Channel | Entry points | Use for |
| --- | --- | --- |
| Server / admin chat blast | `IChatManager.DispatchServerAnnouncement`, `SendAdminAnnouncement` in `Content.Server/Chat/Managers/` | Global server lines, admin notices |
| Station alert levels | `AlertLevelSystem.SetLevel` / `TrySetAdditionalLevel` in `Content.Shared/AlertLevel/` — may call `DispatchStationAnnouncement` when `announce: true` | Green/Blue/… and Fish additional codes |
| Filtered radio | `ChatMessageToManyFiltered` / radio wraps | Targeted radio (ObrNadzor text path) |

Re-find: grep `DispatchServerAnnouncement` and `TrySetAdditionalLevel` on master.

## ObrNadzor announcement half (re-verify on target SHA)

Full session map lives in `ss14-obr-nadzor`. This skill owns sound + text. If an open redesign changes announce/TTS, follow the tree, not this snapshot.

| Piece | Path |
| --- | --- |
| Systems | `Content.Server/_Fish/ObrNadzor/ObrNadzorSystem.cs` + `.Blackout.cs`, `.Observe.cs`, `.Takeover.cs` |
| Shared comps | `ObrNadzorConsoleComponent`, session `ObrNadzorSessionComponent`, eye `ObrNadzorEyeComponent` |
| Alert prototype | `Resources/Prototypes/_Fish/ObrNadzor/alert_levels.yml` — id **`FishNadzor`**, `isAdditional: true`, `selectable: false`, `sound: /Audio/_Fish/Announcements/nadzor.ogg` |
| Locale / audio / tests | `_fish/obr_nadzor.ftl`, `nadzor.ogg`, `ObrNadzorIntegrationTests` |

### Procedure: TTS-off oversight activate

1. `PlayOversightStartSound` — `SharedAudioSystem.PlayGlobal` with the alert prototype `Sound` to the station filter.
2. After delay, `ActivateOversightLevel` calls:

```text
TrySetAdditionalLevel(station, oversightLevel, enabled: true, playSound: false, announce: false, force: true)
```

3. `force: true` is required because the level is not selectable. `announce: false` skips `DispatchStationAnnouncement` (would start TTS / fight the custom sting).
4. Send `alert-level-fish-nadzor-code-announcement` yourself on `ChatChannel.Radio` (wrap with `chat-manager-sender-announcement-wrap-message`), admin-log `LogType.Chat`.

### Blackout pairing

`BeginStationBlackout` records the APC set it disabled; `RestoreBlackout` restores **only** that set. Cancel pending oversight activation before starting another delay (`CancelPendingOversightActivation`). Session teardown: `EndSession` is idempotent; clear eye relay, virtual items, `ReleaseAction`.

## Other speakers

`Content.Server/_Sunrise/AnnouncementSpeaker/AnnouncementSpeakerSystem.cs` is the Sunrise speaker hardware path. A Fish console that must not TTS follows the nadzor pattern: play audio yourself, then chat text with `announce: false` on the alert API.

HUD alert **icons** (`AlertsSystem.ShowAlert`) are unrelated — see `ss14-alerts`.

## MUST

1. Pick one blast path: either alert announce **or** custom PlayGlobal + manual radio text — not both.
2. Keep `FishNadzor` non-selectable additional level; use `force: true` when enabling.
3. Restore only the blackout APC set, not every APC on the station.

## MUST NOT

1. `DispatchServerAnnouncement` from takeover **and** `PlayGlobal` for the same beat.
2. Enabling `announce: true` on the oversight alert path without checking speaker TTS consequences.
3. Forgetting `force: true` on a non-selectable level (set fails; text never sends).

## How to re-verify

1. `rg DispatchServerAnnouncement\|TrySetAdditionalLevel Content.Server/Chat Content.Shared/AlertLevel`
2. Confirm `FishNadzor` prototype still `isAdditional: true`, `selectable: false`, sound `nadzor.ogg`.
3. Confirm current oversight activate flags (`playSound` / `announce` / `force`) and whether radio text is still sent manually.
4. Blackout restore still walks the recorded APC set only (`ss14-power-apc`).

## Related skills


- `ss14-obr-nadzor` — oversight console hub (re-verify architecture)
- `ss14-speech-tts` — SpeechSystem, radio, Sunrise TTS
- `ss14-alerts` — mob alerts vs station alert levels
- `ss14-power-apc` — ApcSystem, ObrNadzor blackout set
- `ss14-surveillance` — SurveillanceCameraSystem / monitors
- `ss14-anti-hallucination` — known false claims agents must not invent
- `ss14-skill-router` — symptom → skill entry map

## Antipatterns

- Dual announcement (chat blast + global sound) for one event.
- Treating `AlertsSystem` HUD icons as station codes.
- Leaving `Opener` set after session start (blocks console — clear once body is stored).
