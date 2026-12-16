---
name: ss14-obr-nadzor
description: "Fish ObrNadzor oversight console hub: session observe/takeover, blackout, announcement/audio split, and related systems. Use when editing FishComputerObrNadzor or Content.* /_Fish/ObrNadzor. Re-verify architecture on master before coding — it can change."
type: knowledge
lifecycle: active
---

# ObrNadzor (oversight console)

Hub for the Fish oversight console (`FishComputerObrNadzor`). Deep dives live in linked skills; this file is the map so an agent does not rediscover the split by grepping.

**Architecture is not frozen.** Master today may use eye/session comps; an open redesign may switch observe to cameras/monitors and change announcement/TTS. Always re-read `Content.Server/_Fish/ObrNadzor/` and `Content.Shared/_Fish/ObrNadzor/` on the SHA you are targeting before writing MUST-level advice into a PR.

## Why it exists

ОСО/ДСО need “look at the station and, if needed, take systems” without a permanent AI and without breaking normal Station AI. The console is a Fish prototype mappers place themselves. No forced map diff.

## Timeless rules

1. **Re-verify the observe path** before editing: open `ObrNadzorSystem*.cs` and shared comps. Do not assume “eye forever” or “cameras forever” from memory or from an old PR.
2. Takeover audio and station text must not fight each other. If the current code plays a custom sting, do not also enable an alert path that starts speaker TTS for the same beat. Prefer: play sound yourself → set alert with flags that skip announce/TTS → send chat text yourself — **only if that is still what the tree does**. Confirm `announce:` / `playSound:` / `PlayGlobal` / `DispatchStationAnnouncement` usages under ObrNadzor.
3. Blackout restores **only the APC set this blackout disabled** (unless the current code documents a different contract — re-read `BeginStationBlackout` / `RestoreBlackout`).
4. Session end is idempotent: tear down whatever the current session owns (relay, virtual items, actions, eye/camera viewers, pending timers) without double-free.
5. Never `AddForceSend` for the whole station for observe (PVS force-send is for targeted overrides, not station-wide).
6. Do not power-depend the console on the LV net it is about to black out.
7. Session hand blockers (if any) must fail hand-offer (`CanHandOff` / `ss14-interaction-system`).

## How to re-verify

| Piece | Path / search |
| --- | --- |
| System + partials | `Content.Server/_Fish/ObrNadzor/ObrNadzorSystem*.cs` |
| Shared comps / UI | `Content.Shared/_Fish/ObrNadzor/` |
| Client BUI | `Content.Client/_Fish/ObrNadzor/` |
| Prototypes | `Resources/Prototypes/_Fish/ObrNadzor/` — id `FishComputerObrNadzor` |
| Locale | `rg obr_nadzor Resources/Locale -g '*.ftl'` |
| Sound | `Resources/Audio/_Fish/Announcements/nadzor.ogg` (confirm if still referenced) |
| Tests | `Content.IntegrationTests/Tests/_Fish/ObrNadzor/` |
| Announcement flags | `rg announce: Content.Server/_Fish/ObrNadzor/` |
| View path | search for eye comps **and** `SurveillanceCamera` / monitor APIs under ObrNadzor — use whichever the tree actually uses |
| Durations | `BlackoutDuration` / `OversightDelay` (or successors) on the console component — **do not hard-code “~20s” from memory** |

## Mental model (re-check; snapshot may change)

```
Console BUI
  → pick station (whitelist)
  → pick observe target (beacon / camera / other — read current UI)
  → Observe: establish view session (eye and/or camera viewers), overlays, optional virtual items, release action
  → Confirm takeover (if still present):
        custom start sound (if still PlayGlobal / equivalent)
        BeginStationBlackout (tracked APC set; duration from DataField)
        delay → activate oversight level / announcement path
              (confirm announce/playSound flags and whether TTS is intentionally off)
  → EndSession: idempotent teardown of whatever this session created
```

**Current snapshot:** open `ObrNadzorConsoleComponent` for duration DataFields. Do not invent timings.

## Reading order

1. This file (session shape + must/must-not).
2. Re-read ObrNadzor server partials on the target SHA.
3. `ss14-announcements-system` — sound vs text vs TTS.
4. `ss14-surveillance` — camera/monitor APIs when the tree uses them.
5. `ss14-power-apc` — blackout set restore.
6. `ss14-virtual-items` / `ss14-interaction-system` — session hand blockers.
7. `ss14-speech-tts` — when announcement paths start TTS.
8. `ss14-pr-workflow` — CI + CodeRabbit reply shape.

## MUST

1. Re-verify observe/takeover architecture on the target SHA before coding.
2. Keep announcement audio and TTS from fighting on the same beat (match the tree’s intentional split).
3. `RestoreBlackout` only the disabled APC set (unless code says otherwise).
4. `EndSession` (or equivalent) is idempotent and clears session-owned state.
5. Failed takeover with invalid targeting clears UI state and refreshes.
6. Cancel pending oversight activation before starting another delay on the same station.

## MUST NOT

1. Hard-code “always eye, never cameras” or “always cameras, never eye” into a skill or PR without reading the current tree.
2. `DispatchServerAnnouncement` plus a custom PlayGlobal for the same beat when the intentional path is custom sound + non-TTS text (confirm on tree).
3. Blindly set `announce: true` on the oversight alert path without checking TTS consequences.
4. `AddForceSend` for the whole station.
5. Leave mover relay / camera viewers / virtual items after session end.
6. Power-depend the console on the net it blacks out.
7. Hand-offer session virtual items (if the session still spawns them).

## Quality check

1. Observe one target, switch target — only one live view session.
2. Takeover: blackout, intended announcement behavior, sound once (if still used).
3. Second takeover while blackout/pending activation is guarded.
4. Disconnect / UI close clears opener and selection.
5. ObrNadzor integration tests still green.

## Related skills


- `ss14-skill-evals` — scenarios to verify an agent picked the right skill
- `ss14-anti-hallucination` — known false claims agents must not invent
- `ss14-skill-router` — symptom → skill entry map
- `ss14-announcements-system` — sound vs text vs TTS
- `ss14-surveillance` — SurveillanceCameraSystem / monitors
- `ss14-power-apc` — ApcSystem, ObrNadzor blackout set
- `ss14-speech-tts` — SpeechSystem, radio, Sunrise TTS
- `ss14-alerts` — mob alerts vs station alert levels
- `ss14-virtual-items` — VirtualItem / Unremoveable vs borg hands
- `ss14-interaction-system` — HandOfferSystem.CanHandOff
- `ss14-actions` — AddAction / RemoveAction for release actions
- `ss14-fish-tests-authoring` — WaitPost / WaitAssertion, Fish integration tests
- `ss14-pr-workflow` — master PRs, CI names, changelog, CodeRabbit replies
