---
name: ss14-wielding
description: "SharedWieldableSystem Try/Can split as the interaction rule's example, with current popup APIs. Use when a two-handed weapon changes."
type: knowledge
lifecycle: active
---

# Wielding

`SharedWieldableSystem` splits **Can** vs **Try**: check with `CanWield`, mutate with `TryWield` / `TryUnwield`. This is the interaction-rule example for predicted two-handed gear. Failure popups use `PopupEntity`, not obsolete `PopupClient`.

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Wieldable/SharedWieldableSystem.cs` | Can/Try/UnwieldAll |
| `Content.Shared/Wieldable/` components | `WieldableComponent`, `WieldingBlockerComponent`, `GunWieldBonusComponent`, `SpeedModifiedOnWieldComponent` |
| `Content.Shared/Wieldable/Events.cs` | `WieldAttemptEvent`, `UnwieldAttemptEvent`, `ItemWieldedEvent`, `ItemUnwieldedEvent` |
| Hands / virtual items | Free-hand requirements while wielded (`ss14-virtual-items`) |

Re-find: `rg public bool CanWield\|TryWield Content.Shared/Wieldable`.

## Public API

```csharp
public bool CanWield(Entity<WieldableComponent?> wieldable, EntityUid user, bool quiet = false)
public bool TryWield(Entity<WieldableComponent?> wieldable, EntityUid user)
public bool TryUnwield(Entity<WieldableComponent?> wieldable, EntityUid user, bool force = false)
public void UnwieldAll(Entity<HandsComponent?> wielder, bool force = false)
```

`TryWield` calls `CanWield`, optional use-delay reset, raises `WieldAttemptEvent` (cancellable via inventory/held relays + `WieldingBlockerComponent`), then sets wielded and raises `ItemWieldedEvent`. `TryUnwield` raises `UnwieldAttemptEvent` unless `force`. `SetWielded` is private — do not mirror it in callers.

Gun accuracy bonuses and speed modifiers subscribe to wielded/unwielded events via `GunWieldBonusComponent` / `SpeedModifiedOnWieldComponent`.

## Procedures

1. **Custom wield gate** — subscribe to `WieldAttemptEvent` / blockers; do not write `Wielded` bools by hand.
2. **Unequip / stun / cuff** — `UnwieldAll` or `TryUnwield(..., force: true)` so virtual hand items clear (`ss14-virtual-items`, `ss14-doafter-system` `BreakOnHandChange`).
3. **Popups** — when `quiet: false`, failures already use `PopupEntity`; keep new messages on that API.
4. **Guns / melee** — consume wielded state via events/components; do not redefine wield in Fish client melee partials (`ss14-weapons-guns`, `ss14-combat-damage`).

## MUST

1. Check `CanWield` before bespoke logic; apply with `TryWield`.
2. Clear wields with `TryUnwield` / `UnwieldAll` on paths that free both hands.
3. Use `PopupEntity` for user-visible failures.

## MUST NOT

1. Writing wielded bools without Try* (misses virtual items / events).
2. Using obsolete `PopupClient`.
3. Forcing wield on clients as authority.
4. Spamming `TryWield` in a loop without `CanWield` / quiet control.

## How to re-verify

| Concern | Search |
| --- | --- |
| Can/Try API | `rg "public bool CanWield\|TryWield\|UnwieldAll" Content.Shared/Wieldable` |
| Events | `Content.Shared/Wieldable/Events.cs` |
| Gun bonus | `rg GunWieldBonus Content.Shared/Wieldable` |
| Popup API | failures should call `PopupEntity`, not obsolete wrappers |

After unequip/stun/cuff changes, ensure `UnwieldAll` (or forced `TryUnwield`) still clears virtual hand items.

## Invariants

- Wielded state changes only through Try* (events + virtual items).
- Blockers cancel via `WieldAttemptEvent` relays, not by writing bools on the item.
- Forced unwield paths must clear both hands' virtual items.

## Related skills

- `ss14-interaction-system` — Can/Try pattern
- `ss14-virtual-items` — offhand / proxy hand blockers while wielding
- `ss14-combat-damage` — melee while wielded
- `ss14-weapons-guns` — wielded guns / GunWieldBonus
- `ss14-doafter-system` — interrupted by hand changes
- `ss14-virtual-items` — hand blockers while wielding
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — popup API preference

## Antipatterns

- Leaving virtual hand items after forced unequip without `UnwieldAll`.
- Treating client prediction as license to skip attempt events.
- Duplicating gun bonus math outside `GunWieldBonusComponent` handlers.
