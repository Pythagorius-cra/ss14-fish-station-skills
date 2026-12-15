---
name: ss14-prediction-system
description: "Client prediction on Fish Station: IGameTiming flags, predicted audio, obsolete popup wrappers, and RandomPredictedSystem. Use when shared code mutates state, plays a sound, or rolls a random number."
type: knowledge
lifecycle: active
---

# Prediction

Shared systems run on the client ahead of the server, then the client rolls back to the last confirmed tick and replays. Inject `IGameTiming` as `[Dependency] private IGameTiming _timing = default!;`.

## Timeless rules

1. **Gameplay state must run on replay.** Do not gate mutations on `IsFirstTimePredicted`. That flag is for side effects (sounds, particles) that must not double-fire.
2. **Server owns networked deletes and despawn arming.** Do not `QueueDel` / `Del` a networked entity from the client during prediction; do not add `TimedDespawnComponent` from the client. Fish casing path: `MarkSpent` returns unless `_net.IsServer`.
3. **Popups:** use `PopupEntity` / non-obsolete coordinate/cursor APIs. `PopupClient` and `PopupPredicted*` are `[Obsolete]` — confirm on `SharedPopupSystem`.
4. **Shared random:** `IRobustRandom` is not stable across replays. Prefer entity/tick seeded helpers (`RandomPredictedSystem`) when both sides must agree; keep pure server rolls behind `_net.IsServer`.
5. There is **no** GitHub workflow named “Ss14 Prediction Safety”. Review still enforces prediction hygiene via rules/skills and CodeRabbit — re-list workflows with `rg '^name:' .github/workflows/*.yml` if someone invents a gate name.

## Timing flags (engine contract)

Re-verify member docs on `IGameTiming` in RobustToolbox if names shift:

| Member | Meaning for gameplay code |
| --- | --- |
| `IsFirstTimePredicted` | True only the first time this tick is simulated. Gate non-helper side effects. |
| `ApplyingState` | True while applying server state. Do not spawn effects or start do-afters here. |
| `InPrediction` | Client simulating past last confirmed tick, not applying state. |
| `CurTick` / `LastRealTick` | Simulated tick vs last server-confirmed tick. |

Systems that only write networked components + chat may not need these flags. Systems that add despawn/delete authority must still check server.

## How to re-verify

| Topic | Path / search |
| --- | --- |
| Obsolete popups | `Content.Shared/Popups/SharedPopupSystem.cs` — `[Obsolete]` |
| Predicted audio helpers | `SharedAudioSystem` / call sites `PlayPredicted`, `PlayPvs` |
| Fish casing server gate | `Content.Shared/_Fish/Weapons/Casings/SpentCasingSystem.cs` — `IsServer` |
| Caseless delete | `SharedGunSystem.Revolver` — `DeleteOnSpawn` + `IsServer` |
| Predicted random | `Content.Shared/_Sunrise/Random/RandomPredictedSystem*.cs` — `NextForEntity` |
| Dirty / networked fields | component `[AutoNetworkedField]` + `Dirty` / `DirtyField` |

## Audio

- `PlayPredicted(sound, source, user)` — shared interaction form; user already predicted the sound.
- Unguarded `PlayPvs` inside a predicted gun path can repeat on every replay unless already gated upstream. Do not add a second unguarded eject sound next to `EjectCartridge`.
- Server-only paths (e.g. ObrNadzor takeover `PlayGlobal`) are not predicted interactions — still avoid double announcements.

## Random numbers

Entity-seeded API lives in `RandomPredictedSystem.EntityBased.cs` (names historically: `NextForEntity`, `NextFloatForEntity`, `ProbForEntity`, `PickForEntity`). Seed ties to entity + `CurTick`. Class comments note the stream is not high-quality crypto RNG — use for agreement, not beauty.

## Deleting entities

Predicted spawning uses the engine predicted-spawn path and rolls back by deleting predicted-spawn entities. A server entity that was only predicted-deleted comes back and logs an error. Caseless revolver path deletes only when `_netManager.IsServer` after clearing the cylinder slot — open `SharedGunSystem.Revolver.cs` and search `DeleteOnSpawn`.

## State and Dirty

- Networked offer/state components: assign fields then `Dirty`.
- `SetCartridgeSpent` dirties `Spent` (historically `DirtyField` before assign) then raises `SpentAmmoChangedEvent`. Casing system listens to the event; `SpentCasingComponent` itself is not a networked component.
- `[AutoPausedField]` on timestamps is **pause** bookkeeping, not prediction.

## Related skills

- `ss14-skill-evals` — scenarios to verify an agent picked the right skill
- `ss14-anti-hallucination` — known false claims agents must not invent
- `ss14-skill-router` — symptom → skill entry map
- `ss14-netcode-system` — AutoNetworkedField, Dirty
- `ss14-pvs-system` — PvsSystem, ExpandPvsEvent, AddForceSend
- `ss14-audio-system` — PlayPvs / PlayPredicted / PlayGlobal
- `ss14-ecs-systems` — EntitySystem order, EntityQuery, _Fish partials, Try/Can/Do
- `ss14-physics-system` — PreventCollideEvent, shoves, throwing

## Antipatterns

- Gating gameplay state on `IsFirstTimePredicted`.
- Playing `PlayPvs` from a shared handler with neither predicted helper nor first-time gate.
- Reading `IRobustRandom` in shared combat both sides run.
- Deleting caseless ammo on the client because `DeleteOnSpawn` is true.
- Adding `TimedDespawnComponent` from the client.
- Calling obsolete `PopupClient` because an old rule example still shows it.
