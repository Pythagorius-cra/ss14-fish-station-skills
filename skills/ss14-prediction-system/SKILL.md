---
name: ss14-prediction-system
description: "Client prediction on Fish Station: IGameTiming flags, predicted audio, obsolete popup wrappers, and RandomPredictedSystem. Use when shared code mutates state, plays a sound, or rolls a random number."
type: knowledge
lifecycle: active
---

# Prediction

Shared systems run on the client ahead of the server, then the client rolls back to the last confirmed tick and replays. The engine type is `IGameTiming`. Fish content injects it as `[Dependency] private IGameTiming _timing = default!;`.

There is no GitHub workflow named "Ss14 Prediction Safety". CodeRabbit still reviews shared mutations against `.agents/skills/ss14-prediction` inside the game repo. The checks below are the ones that match the current content and `Content.Shared/Popups/SharedPopupSystem.cs`.

## Timing flags

| Member | Meaning for gameplay code |
| --- | --- |
| `IsFirstTimePredicted` | True only the first time this tick is simulated. False on replays. Gate sounds and other side effects that are not using a predicted helper. |
| `ApplyingState` | True while the client applies a server state. Do not spawn effects or start do-afters here. |
| `InPrediction` | True when the client is simulating past the last confirmed tick and is not applying state. |
| `CurTick` | Tick currently being simulated, including predicted ticks. |
| `LastRealTick` | Last tick the server has confirmed. |

`HandOfferSystem` does not need these flags. It only writes a networked component and sends chat through `SharedChatSystem`. `SpentCasingSystem.MarkSpent` is different: it returns unless `_net.IsServer`, because adding `TimedDespawnComponent` is server authority. `SharedCuffableSystem.Fish` returns when `_net.IsClient` before it cancels a do-after.

## Audio

`SharedAudioSystem` lives in `Robust.Shared.Audio.Systems`. Call sites on this fork:

- `Audio.PlayPvs(...)` in `SharedGunSystem.EjectCartridge` for the eject sound. That plays for everyone who can see the entity. Inside a predicted gun shot this repeats on every replay unless the gun system already gated it. Do not add another unguarded `PlayPvs` next to it.
- `_audio.PlayGlobal(detail.Sound, filter, true)` in `ObrNadzorSystem.Blackout.PlayOversightStartSound`. That path is server-only takeover code, not a predicted interaction.
- `PlayPredicted(sound, source, user)` is the shared-interaction form. The wield example in `.agents/rules/ss14-interaction-flow.md` uses it. The user argument is the client that already predicted the sound, so the server does not play it again for them.

## Popups

`SharedPopupSystem` marks these obsolete: `PopupPredicted`, `PopupPredictedCursor`, `PopupPredictedCoordinates`, and `PopupClient`. The attribute text says popups are predicted by `PopupEntity`, `PopupCoordinates`, and `PopupCursor`.

Current call sites:

- `SpentCasingSystem` uses `_popup.PopupEntity(Loc.GetString("fish-spent-casing-no-pickup"), uid, args.User)`.
- `SharedFishIpcModuleSystem.CanInsertModule` uses `PopupEntity` with the host as the popup entity and the user as the recipient.
- `SharedCuffableSystem` uses `PopupEntity` with `Filter.Pvs` when telling bystanders that an uncuff started, and a direct `PopupEntity` for the pushed player (`fish-cuffable-breakout-interrupted`).

Do not copy `PopupClient` from the older wield snippet in the interaction rule.

## Random numbers

`IRobustRandom` is not stable across prediction replays. Sunrise added `Content.Shared/_Sunrise/Random/RandomPredictedSystem.cs`. The entity-seeded API is in `RandomPredictedSystem.EntityBased.cs`:

```csharp
public int NextForEntity(EntityUid ent, int minValue = 0, int maxValue = int.MaxValue)
```

The same partial file also exposes `NextFloatForEntity`, `ProbForEntity`, and `PickForEntity`. The seed is tied to the entity and `CurTick`. The class comment says the sequence will not look like a high-quality random stream, because the seed formula is simple. Use it when both sides must agree. Keep server-only rolls on `IRobustRandom` inside an `_net.IsServer` branch.

## Deleting entities

Do not `QueueDel` or `Del` a networked entity from the client during prediction. The revolver caseless path deletes only when `_netManager.IsServer`:

```csharp
// Content.Shared/Weapons/Ranged/Systems/SharedGunSystem.Revolver.cs
if (cartridge.DeleteOnSpawn)
{
    ent.Comp.AmmoSlots[index] = null;
    ent.Comp.Chambers[index] = null;
    if (_netManager.IsServer)
        Del(ammoEnt.Value);
}
```

Predicted spawning uses the engine's predicted-spawn path and is rolled back by deleting entities that carry the predicted-spawn component. A server entity that was only predicted-deleted comes back and logs an error.

## State and Dirty

`HandOfferComponent` is `[NetworkedComponent, AutoGenerateComponentState]` and its fields are `[AutoNetworkedField]`. `DoOffer` assigns the fields and calls `Dirty(user, offer)`.

`SharedGunSystem.SetCartridgeSpent` uses `DirtyField(uid, cartridge, nameof(CartridgeAmmoComponent.Spent))` before it assigns `Spent`, then raises `SpentAmmoChangedEvent`. The casing system listens to the event. It does not network `SpentCasingComponent`.

`[AutoPausedField]` on `SpentCasingComponent.SpentAt` is pause bookkeeping, not prediction. Pause time is not a predicted tick.

## Related skills

- `ss14-skill-evals` — scenarios to verify an agent picked the right skill
- `ss14-anti-hallucination` — known false claims agents must not invent
- `ss14-skill-router` — symptom → skill entry map
- `ss14-netcode-system` — AutoNetworkedField, Dirty
- `ss14-pvs-system` — PvsSystem, ExpandPvsEvent, AddForceSend
- `ss14-audio-system` — PlayPvs / PlayPredicted / PlayGlobal, nadzor.ogg
- `ss14-ecs-systems` — EntitySystem order, EntityQuery, _Fish partials, Try/Can/Do
- `ss14-physics-system` — PreventCollideEvent, shoves, throwing

## Antipatterns

- Gating gameplay state changes on `IsFirstTimePredicted`. That flag is for side effects. The state change has to run again on replay or the replay diverges.
- Playing `PlayPvs` from a shared handler with no predicted helper and no `IsFirstTimePredicted` check.
- Reading `IRobustRandom` in shared combat code that both sides run.
- Deleting caseless ammo on the client because `DeleteOnSpawn` is true.
- Adding `TimedDespawnComponent` from the client. `MarkSpent` is server-only.
- Calling obsolete `PopupClient` because an old rule example still shows it.
