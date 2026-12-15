---
name: ss14-jukebox
description: "JukeboxSystem and JukeboxPrototype tracks restored in PR #584. Use when a music track or the jukebox UI changes."
type: knowledge
lifecycle: active
---

# Jukebox

Station jukebox playback is `JukeboxSystem` (server) with shared `SharedJukeboxSystem`, `JukeboxComponent`, `JukeboxPrototype`, and BUI messages. Tracks are prototypes — restore/add songs via prototypes + audio resources, not hardcoded client playlists. General audio helpers are `ss14-audio-system`.

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Server/Audio/Jukebox/JukeboxSystem.cs` | Server playback / UI |
| `Content.Shared/Audio/Jukebox/SharedJukeboxSystem.cs` | Shared |
| `Content.Shared/Audio/Jukebox/JukeboxComponent.cs` | Component |
| `Content.Shared/Audio/Jukebox/JukeboxPrototype.cs` | Track prototypes |
| `Content.Shared/Audio/Jukebox/JukeboxUi.cs` | BUI messages |
| `Content.Client/Audio/Jukebox/JukeboxSystem.cs` | Client |
| `Content.Client/Audio/Jukebox/JukeboxBoundUserInterface.cs` | BUI |
| `Content.Client/Audio/Jukebox/JukeboxMenu.xaml.cs` | Menu |

## Public API

Server `JukeboxSystem` handles selection/playback messages from `JukeboxUi` and drives `SharedAudioSystem` playback. Read `JukeboxSystem.cs` for the exact message handlers before inventing `PlayTrack` names. `JukeboxPrototype` defines available songs.

## Fish-specific notes

PR #584 restored jukebox tracks — verify prototypes on master before documenting missing songs as a code bug. ObrNadzor announcement stings are **not** jukebox tracks (`ss14-obr-nadzor`, `ss14-audio-system`, `ss14-announcements-system`). TTS-off radio text is separate (`ss14-speech-tts`).

## MUST

1. Add/change songs via `JukeboxPrototype` + audio RSI/OGG paths.
2. Drive playback through jukebox systems / BUI messages, not client-only Audio play as authority.
3. Keep power/access checks the machine already uses (`ss14-access`, power receivers).

## MUST NOT

1. Hardcoding a client playlist that ignores prototypes.
2. Using jukebox as the path for CC announcement stings.
3. Claiming unrestored tracks without checking #584 / current prototypes.

## Related skills

- `ss14-audio-system` — SharedAudioSystem playback
- `ss14-ui-hud` — BUI/XAML
- `ss14-access` — machine access
- `ss14-announcements-system` — station announcements ≠ jukebox
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — PR #584 facts

## Notes for agents

- Prefer `ss14-audio-system` for raw `PlayPvs` / global playback; this skill owns track prototypes and machine BUI.
- Power loss should refresh or close the UI the same way other activatable machines do (`ss14-ui-hud`).
- Do not invent a `PlayJukeboxTrack` name — read `JukeboxSystem` message handlers for the real entry points.

## Antipatterns

- Playing global admin music through the jukebox entity API.
- Leaving BUI open state after power loss without UI refresh.
- Using obsolete `PopupClient`; prefer `PopupEntity`.

## Cross-checks

- Route via `ss14-skill-router` when the symptom is ambiguous.
- Refuse invented APIs with `ss14-anti-hallucination`.
- Prefer `PopupEntity` over obsolete `PopupClient` in fail paths.
