---
name: ss14-status-effects
description: "StatusEffectsSystem and the newer StatusEffectNew path. Use when a stun, drunk, or temporary effect is applied."
type: knowledge
lifecycle: active
---

# Status effects

There are two stacks: legacy `Content.Shared/StatusEffect/StatusEffectsSystem` (string keys) and newer `Content.Shared/StatusEffectNew/` (effect entity prototypes + container). Prefer the stack already used by the component you edit. Rejuvenate removes effects marked with `RejuvenateRemovedStatusEffectComponent`.

## Timeless rules

1. Add/remove using the stack already wired to that effect (legacy string key vs StatusEffectNew `EntProtoId`) — do not mix them interchangeably.
2. Honor legacy `CanApplyEffect` / new `CanAddStatusEffect` and `BeforeStatusEffectAddedEvent` cancellation.
3. Mutate durations with Try* helpers (`TryAddTime` / `TrySetTime` / duration overloads) — do not write end times by hand when API exists.
4. Remove via `TryRemoveStatusEffect` — do not delete the status container entity as a shortcut.
5. Prefer `PopupEntity` for player-facing effect fails (obsolete `PopupClient` forbidden).

## How to re-verify

| Topic | Path / search |
| --- | --- |
| Legacy string-key API | `Content.Shared/StatusEffect/StatusEffectsSystem.cs` |
| New container system | `Content.Shared/StatusEffectNew/StatusEffectsSystem.cs` — `CanAddStatusEffect` |
| New Try* API | `Content.Shared/StatusEffectNew/StatusEffectSystem.API.cs` |
| Relays / alerts / permanent | `StatusEffectSystem.Relay.cs`, alert / examinable / permanent systems |
| Consumers | stun / drunk / flash comps; cuff stun bonus (`ss14-combat-damage`) |

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/StatusEffect/StatusEffectsSystem.cs` | Legacy string-key API |
| `Content.Shared/StatusEffectNew/StatusEffectsSystem.cs` | New container/apply |
| `Content.Shared/StatusEffectNew/StatusEffectSystem.API.cs` | New public Try* API |
| `StatusEffectSystem.Relay.cs` / alert / examinable / permanent | New partials |
| Stun/drunk/flash status comps | Consumers |

## Public API

Legacy (`Content.Shared.StatusEffect`):

```csharp
public bool TryAddStatusEffect(EntityUid uid, string key, TimeSpan time, bool refresh, string component, /* ... */)
public bool TryRemoveStatusEffect(EntityUid uid, string key, /* ... */)
public bool TryRemoveAllStatusEffects(EntityUid uid, /* ... */)
public bool HasStatusEffect(EntityUid uid, string key, /* ... */)
public bool CanApplyEffect(EntityUid uid, string key, StatusEffectsComponent? status = null)
public bool TryAddTime / TryRemoveTime / TrySetTime / TryGetTime
```

StatusEffectNew API partial:

```csharp
public bool CanAddStatusEffect(EntityUid uid, EntProtoId effectProto)
public bool TryAddStatusEffectDuration(/* overloads */)
public bool TrySetStatusEffectDuration(/* overloads */)
public bool TryUpdateStatusEffectDuration(/* overloads */)
public bool TryRemoveStatusEffect(EntityUid target, EntProtoId effectProto)
public bool TryGetStatusEffect(EntityUid target, EntProtoId effectProto, out EntityUid? effect)
public bool TryGetTime(/* ... */)
public bool TryGetMaxTime<T>(/* ... */)
public bool TryAddTime / TryRemoveTime / TrySetTime
public bool TryEffectsWithComp<T>(/* ... */)
public bool TryGetEffectsEndTimeWithComp<T>(/* ... */)
```

Events (new): `StatusEffectAppliedEvent`, `StatusEffectRemovedEvent`, `BeforeStatusEffectAddedEvent`, start/end time updated events.

## Fish-specific notes

Cuff stun bonus shortens cuff times via stun state — it does not replace status APIs (`ss14-combat-damage`). Zombie pending infection may use status-like comps (`ss14-zombies`). Prefer `PopupEntity` for player-facing effect fails.

## MUST

1. Add/remove using the stack already wired to that effect (legacy key vs EntProtoId).
2. Honor `BeforeStatusEffectAddedEvent` / legacy can-apply checks.
3. Use duration Try* helpers instead of writing end times by hand when API exists.

## MUST NOT

1. Mixing legacy string keys with StatusEffectNew proto ids interchangeably.
2. Client-authoritative permanent stuns.
3. Deleting the status container entity instead of `TryRemoveStatusEffect`.

## Related skills


- `ss14-combat-damage` — stamina / disarm / stun bonus
- `ss14-medical` — chem status effects
- `ss14-chemistry` — reagent effects
- `ss14-zombies` — pending infection
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — two status stacks

## Antipatterns

- Adding both stacks for the same effect “to be safe”.
- Using obsolete `PopupClient`; prefer `PopupEntity`.
