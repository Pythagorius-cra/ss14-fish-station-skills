---
name: ss14-speech-tts
description: "Speech, radio chat, and Sunrise TTS, including why ObrNadzor disables alert announce. Use when a spoken line or TTS voice changes."
type: knowledge
lifecycle: active
---

# Speech and TTS

`SpeechSystem` toggles speech capability. Accents and listening live under `Content.Shared/Speech/EntitySystems/`. Sunrise TTS is `TTSSystem` / `TTSManager` with shared TTS events/components. ObrNadzor disables alert announce / uses text when TTS-off paths apply — see `ss14-obr-nadzor` / `ss14-announcements-system`.

## Timeless rules

1. Enable/disable speaking with `SetSpeech` — not ad-hoc mute flags outside speech/status systems.
2. Route TTS through Sunrise TTS events (`PlayTTSEvent` / siblings) — do not invent Fish TTS APIs that ignore them.
3. Keep accents as speech systems, not chat string replaces in random UIs.
4. ObrNadzor must keep a text/audio fallback when TTS-off paths apply — do not “fix” missing TTS by deleting announcement audio (`ss14-obr-nadzor`, `ss14-audio-system`).
5. Prefer `PopupEntity` for mute notices (obsolete `PopupClient` forbidden).

## How to re-verify

| Topic | Path / search |
| --- | --- |
| Speech toggle | `Content.Shared/Speech/SpeechSystem.cs` — `SetSpeech` |
| Accents / listen / noise | `Content.Shared/Speech/EntitySystems/` |
| Mute status | `MutedStatusEffectSystem` |
| Sunrise TTS | `Content.Server/_Sunrise/TTS/TTSSystem.cs`, `TTSManager.cs`, sanitize partial |
| Shared TTS types | `Content.Shared/_Sunrise/TTS/` — `PlayTTSEvent`, voices |
| ObrNadzor TTS-off | `ss14-obr-nadzor` / `ss14-announcements-system` |

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Speech/SpeechSystem.cs` | `SetSpeech` |
| Accent systems under `Content.Shared/Speech/EntitySystems/` | OwO, pirate, southern, german, … |
| `ListeningSystem` / `SpeechNoiseSystem` | Listen / noise |
| `MutedStatusEffectSystem` | Mute status |
| `Content.Server/_Sunrise/TTS/TTSSystem.cs` | TTS server |
| `TTSSystem.Sanitize.cs` / `TTSManager.cs` | Sanitize / manager |
| `Content.Shared/_Sunrise/TTS/*.cs` | `TTSComponent`, `PlayTTSEvent`, voices |
| DB TTS voice migrations | Voice persistence |

## Public API

```csharp
// SpeechSystem
public void SetSpeech(EntityUid uid, bool value, SpeechComponent? component = null)
```

TTS raises/handles shared events such as `PlayTTSEvent`, `StopTTSEvent`, `RequestPreviewTTSEvent`. Voice prototypes: `TTSVoicePrototype`. Prefer reading `TTSSystem` for playback entry points before inventing `SpeakTTS` names.

## Fish-specific notes

ObrNadzor announcement audio may use `nadzor.ogg` while TTS/radio text paths stay available when voice is off — do not “fix” missing TTS by deleting announcement audio (`ss14-audio-system`). Profile TTS voice fields touch preferences/DB (`ss14-preferences`, `ss14-databases-migrations`).

## MUST

1. Enable/disable speaking with `SetSpeech`.
2. Route TTS through Sunrise TTS systems/events, not ad-hoc client sound spam as voice.
3. Keep accents as speech systems, not chat string replaces in random UIs.

## MUST NOT

1. Client-authoritative permanent mute without status effects (`ss14-status-effects`).
2. Breaking ObrNadzor announce by forcing TTS-only with no text fallback.
3. Inventing Fish TTS APIs that ignore Sunrise `PlayTTSEvent`.

## Related skills

- `ss14-obr-nadzor` — announce / TTS-off behavior
- `ss14-announcements-system` — station announcements
- `ss14-audio-system` — raw audio playback
- `ss14-holopad` — voice through holopad
- `ss14-status-effects` — mute effects
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — TTS/announce myths

## Notes for agents

- Accent systems transform speech events — do not string-replace chat in random UIs.
- Holopad voice paths still depend on speech being enabled (`ss14-holopad`).
- Cross-link `ss14-announcements-system` when station announce TTS doubles with nadzor text.

## Antipatterns

- Sanitizing TTS twice in content and again incorrectly in a Fish partial.
- Using obsolete `PopupClient` for mute notices; prefer `PopupEntity`.

## Cross-checks

- Route via `ss14-skill-router` when the symptom is ambiguous.
- Refuse invented APIs with `ss14-anti-hallucination`.
- Prefer `PopupEntity` over obsolete `PopupClient` in fail paths.
