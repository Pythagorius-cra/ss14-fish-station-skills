---
name: ss14-obr-nadzor
description: "Fish ObrNadzor oversight console from PR #627: observe beacons, session takeover, blackout, text-only announcement, virtual items. Use when editing FishComputerObrNadzor or any system it touches."
type: knowledge
lifecycle: active
---

# ObrNadzor (oversight console)

Hub for merged oversight console work (historically PR `#627`). Deep dives live in linked skills; this file is the map so an agent does not rediscover the split by grepping.

## Why it exists

ОСО/ДСО need “look at the station and, if needed, take systems” without a permanent AI and without breaking normal Station AI. The console is a Fish prototype mappers place themselves (`FishComputerObrNadzor`). No forced map diff.

## Timeless rules

1. Observe / takeover use **nadzor eye + session comps**, not `SurveillanceCameraSystem`.
2. Takeover audio: play custom sound yourself; set alert with **`announce: false`** (and typically `playSound: false`); send radio text yourself — avoids TTS fighting the speaker.
3. Blackout restores **only the APC set this blackout disabled**.
4. `EndSession` is idempotent: remove relay, delete matching virtual items, remove action, delete eye.
5. Never `AddForceSend` for the whole station for the eye (`ss14-pvs-system`).
6. Do not depend the console on the LV net it is about to black out.
7. Session virtual items must fail `CanHandOff` (`ss14-interaction-system`).

## How to re-verify

| Piece | Path / search |
| --- | --- |
| System + partials | `Content.Server/_Fish/ObrNadzor/ObrNadzorSystem*.cs` (Blackout / Observe / Takeover) |
| Shared comps | `Content.Shared/_Fish/ObrNadzor/` — session, eye, console fields |
| Client BUI | `Content.Client/_Fish/ObrNadzor/` |
| Prototypes | `Resources/Prototypes/_Fish/ObrNadzor/` — id `FishComputerObrNadzor` |
| Locale | `rg obr_nadzor Resources/Locale -g '*.ftl'` |
| Sound | `Resources/Audio/_Fish/Announcements/nadzor.ogg` (confirm path if moved) |
| Tests | `Content.IntegrationTests/Tests/_Fish/ObrNadzor/` |
| Announcement flags | `rg announce: Content.Server/_Fish/ObrNadzor/` |
| Virtual items | `AddVirtualItems` / `DeleteInHandsMatching` |
| Durations | `BlackoutDuration` / `OversightDelay` on console component |

`ObrNadzorSessionComponent` is session state on the actor; eye gets `ObrNadzorEyeComponent`. Do not confuse operator comps with the session written in takeover — read the takeover partial.

## Mental model

```
Console BUI
  → pick station (whitelist)
  → pick NavMap beacon
  → Observe: spawn eye, overlays, virtual items, release action
  → Confirm takeover:
        PlayOversightStartSound (PlayGlobal)
        BeginStationBlackout (tracked APC set; duration from console DataField)
        delay → ActivateOversightLevel
              TrySetAdditionalLevel(..., playSound: false, announce: false, force: true)
              radio text for the oversight announcement key
  → EndSession: idempotent teardown
```

**Current snapshot (re-read component defaults):** `BlackoutDuration` and `OversightDelay` are DataFields on the console component (historically on the order of tens of seconds / a few seconds — **do not hard-code “~20s” from memory**; open `ObrNadzorConsoleComponent`).

Switching beacon or console for the same actor must drop the previous observe eye. A second live session is guarded. Closing the UI clears beacon selection so a stale opener cannot block the console.

## Reading order

1. This file (session shape + must/must-not).
2. `ss14-announcements-system` — sound vs TTS-off radio text.
3. `ss14-surveillance` — why this is not `SurveillanceCameraSystem`.
4. `ss14-power-apc` — blackout set restore.
5. `ss14-virtual-items` — session hand blockers and `CanHandOff`.
6. `ss14-audio-system` — `PlayGlobal` / nadzor sound.
7. `ss14-ui-hud` — BUI windows and confirm dialog.
8. `ss14-pvs-system` — eye PVS, no station-wide `AddForceSend`.
9. `ss14-pythagorius-workflow` — review reply templates.

## MUST

1. Keep observe/takeover on nadzor comps — not surveillance cameras.
2. Custom audio + `announce: false` + radio text.
3. `RestoreBlackout` only the disabled APC set.
4. `EndSession` uses mover `RemoveRelay` and `_virtualItem.DeleteInHandsMatching`.
5. Failed takeover with invalid beacon clears targeting and refreshes UI.
6. Cancel pending oversight activation before starting another delay on the same station.

## MUST NOT

1. `DispatchServerAnnouncement` plus `PlayGlobal` for the same beat (double message).
2. `announce: true` on the oversight / Fish nadzor alert level path.
3. `AddForceSend` for the whole station.
4. Leave `RelayInputMoverComponent` after `EndSession`.
5. Power-depend the console on the net it blacks out.
6. Hand-offer session virtual items.

## Quality check

1. Observe one beacon, switch beacon — only one eye.
2. Takeover: blackout, firm radio text, no TTS, sound once.
3. Second takeover while blackout/pending activation is guarded.
4. Disconnect / UI close clears opener and beacon selection.
5. ObrNadzor integration tests still green.

## Related skills

- `ss14-skill-evals` — scenarios to verify an agent picked the right skill
- `ss14-anti-hallucination` — known false claims agents must not invent
- `ss14-skill-router` — symptom → skill entry map
- `ss14-announcements-system` — ObrNadzor sound vs TTS-off radio text
- `ss14-surveillance` — SurveillanceCameraSystem vs nadzor eye
- `ss14-power-apc` — ApcSystem, ObrNadzor blackout set
- `ss14-audio-system` — PlayPvs / PlayPredicted / PlayGlobal
- `ss14-speech-tts` — SpeechSystem, radio, Sunrise TTS
- `ss14-alerts` — mob alerts vs station alert levels
- `ss14-virtual-items` — VirtualItem / Unremoveable vs borg hands
- `ss14-interaction-system` — HandOfferSystem.CanHandOff
- `ss14-actions` — AddAction / RemoveAction for ReleaseAction
- `ss14-ui-hud` — BUI, XAML, EUI
- `ss14-pvs-system` — PvsSystem, ExpandPvsEvent, AddForceSend
- `ss14-netcode-system` — AutoNetworkedField, Dirty
- `ss14-tests-authoring` — WaitPost / WaitAssertion, Fish integration tests
- `ss14-pythagorius-workflow` — PR body shape, Can* gates, CodeRabbit templates
- `ss14-pr-workflow` — master PRs, CI names, changelog, auto-draft label
