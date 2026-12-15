---
name: ss14-obr-nadzor
description: "Fish ObrNadzor oversight console from PR #627: observe beacons, session takeover, blackout, text-only announcement, virtual items. Use when editing FishComputerObrNadzor or any system it touches."
type: knowledge
lifecycle: active
---

# ObrNadzor (oversight console)

Hub for PR `#627`. Deep dives live in the linked skills; this file is the map so an agent does not rediscover the split by grepping.

## Why it exists

ОСО/ДСО need “look at the station and, if needed, take systems” without a permanent AI and without breaking normal Station AI. The console is a Fish prototype mappers place themselves (`FishComputerObrNadzor`). No forced map diff.

## Reading order

1. This file (session shape + must/must-not).
2. `ss14-announcements-system` — sound vs TTS-off radio text.
3. `ss14-surveillance` — why this is not `SurveillanceCameraSystem`.
4. `ss14-power-apc` — blackout set restore.
5. `ss14-virtual-items` — session hand blockers and `CanHandOff`.
6. `ss14-audio-system` — `PlayGlobal` / `nadzor.ogg`.
7. `ss14-ui-hud` — BUI windows and confirm dialog.
8. `ss14-pvs-system` — eye PVS, no station-wide `AddForceSend`.
9. `ss14-pythagorius-workflow` — how review threads on this PR were closed.

## Source of truth

| Piece | Path |
| --- | --- |
| System | `Content.Server/_Fish/ObrNadzor/ObrNadzorSystem.cs` |
| Blackout partial | `ObrNadzorSystem.Blackout.cs` |
| Observe partial | `ObrNadzorSystem.Observe.cs` |
| Takeover partial | `ObrNadzorSystem.Takeover.cs` |
| Shared comps | `Content.Shared/_Fish/ObrNadzor/` |
| Client BUI | `Content.Client/_Fish/ObrNadzor/ObrNadzorBoundUserInterface.cs` |
| Windows | `ObrNadzorWindow.xaml`, `ObrNadzorConfirmWindow.xaml` |
| Prototypes | `Resources/Prototypes/_Fish/ObrNadzor/` |
| Locale | `Resources/Locale/en-US/_strings/_fish/obr_nadzor.ftl` (+ `ru-RU`) |
| Sound | `Resources/Audio/_Fish/Announcements/nadzor.ogg` |
| Tests | `Content.IntegrationTests/Tests/_Fish/ObrNadzor/ObrNadzorIntegrationTests.cs` |

Session state on the actor is `ObrNadzorSessionComponent`. The eye entity gets `ObrNadzorEyeComponent`. `ObrNadzorOperatorComponent` is not the session component written in `TryStartTakeover`.

## Mental model

```
Console BUI
  → pick station (StationWhitelist, default StandardNanotrasenStation)
  → pick NavMap beacon
  → Observe: spawn eye, overlays, virtual items, release action
  → Confirm takeover:
        PlayOversightStartSound (alert Sound via PlayGlobal)
        BeginStationBlackout (~20s, tracked APC set)
        delay → ActivateOversightLevel
              TrySetAdditionalLevel(..., playSound: false, announce: false, force: true)
              send alert-level-fish-nadzor-code-announcement on ChatChannel.Radio
  → EndSession: idempotent teardown (relay, virtual items, action, eye)
```

Switching beacon or console for the same actor must drop the previous observe eye. A second live session is guarded. Closing the UI clears beacon selection so a stale `Opener` cannot block the console.

## MUST

1. Keep observe and takeover on the nadzor eye / session comps — not on `SurveillanceCameraSystem`.
2. Takeover announcement: custom audio yourself, then radio text with alert `announce: false` so TTS stays off.
3. Blackout restores only the APC set this blackout disabled (`RestoreBlackout`).
4. `EndSession` uses `RemoveRelay` (CodeRabbit) and `_virtualItem.DeleteInHandsMatching`.
5. `CanStartTakeover` failure with `invalidBeacon` clears targeting and refreshes UI.
6. Cancel pending oversight activation before starting another delay on the same station.

## MUST NOT

1. `DispatchServerAnnouncement` plus `PlayGlobal` for the same beat (double message).
2. `announce: true` on `FishNadzor` / oversight level (TTS + cuts the speaker sound).
3. `AddForceSend` for the whole station.
4. Leave `RelayInputMoverComponent` after `EndSession`.
5. Depend the console on the LV net it is about to black out.
6. Hand-offer the session virtual items — they must fail `CanHandOff` (`ss14-interaction-system`).

## Quality check

1. Observe one beacon, switch beacon — only one eye.
2. Takeover: blackout, firm radio text, no TTS, sound once.
3. Second takeover while blackout/pending activation is guarded.
4. Disconnect / UI close clears opener and beacon selection.
5. `ObrNadzorIntegrationTests` still green.

## Related skills

- `ss14-skill-evals` — scenarios to verify an agent picked the right skill
- `ss14-anti-hallucination` — known false claims agents must not invent
- `ss14-skill-router` — symptom → skill entry map
- `ss14-announcements-system` — ObrNadzor sound vs TTS-off radio text
- `ss14-surveillance` — SurveillanceCameraSystem vs nadzor eye
- `ss14-power-apc` — ApcSystem, ObrNadzor blackout set
- `ss14-audio-system` — PlayPvs / PlayPredicted / PlayGlobal, nadzor.ogg
- `ss14-speech-tts` — SpeechSystem, radio, Sunrise TTS
- `ss14-alerts` — mob alerts vs station alert levels
- `ss14-virtual-items` — VirtualItem / Unremoveable vs borg hands
- `ss14-interaction-system` — HandOfferSystem.CanHandOff
- `ss14-actions` — AddAction / RemoveAction for ReleaseAction
- `ss14-ui-hud` — BUI, XAML, EUI
- `ss14-pvs-system` — PvsSystem, ExpandPvsEvent, AddForceSend
- `ss14-netcode-system` — AutoNetworkedField, Dirty
- `ss14-tests-authoring` — WaitPost / WaitAssertion, Fish integration tests
- `ss14-pythagorius-workflow` — PR body shape, Can* gates, CodeRabbit agree/decline templates
- `ss14-pr-workflow` — master PRs, CI names, changelog, auto-draft label
