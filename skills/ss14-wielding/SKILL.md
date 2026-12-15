---
name: ss14-wielding
description: "SharedWieldableSystem Try/Can split as the interaction rule's example, with current popup APIs. Use when a two-handed weapon changes."
type: knowledge
lifecycle: active
---

# Wielding

`SharedWieldableSystem` splits **Can** vs **Try**: check with `CanWield`, mutate with `TryWield` / `TryUnwield`. This is the interaction-rule example for predicted two-handed gear. Popups use `PopupEntity`, not obsolete `PopupClient`.

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Wieldable/SharedWieldableSystem.cs` | Can/Try wield API |
| Wieldable components under `Content.Shared/Wieldable/` | `WieldableComponent` |
| Hands / virtual item systems | Blocked hands while wielding |
| Melee / gun systems | Consumers of wielded state |

## Public API

```csharp
public bool CanWield(Entity<WieldableComponent?> wieldable, EntityUid user, bool quiet = false)
public bool TryWield(Entity<WieldableComponent?> wieldable, EntityUid user)
public bool TryUnwield(Entity<WieldableComponent?> wieldable, EntityUid user, bool force = false)
public void UnwieldAll(Entity<HandsComponent?> wielder, bool force = false)
```

## Fish-specific notes

Follow the same Can/Try split as other Fish interaction systems (`ss14-interaction-system`). Virtual items / unremoveable blockers interact with wielded two-hand weapons (`ss14-virtual-items` if present). Melee lunge Fish client partial must not redefine wield.

## MUST

1. Check `CanWield` before custom logic; apply with `TryWield`.
2. Clear wields with `TryUnwield` / `UnwieldAll` on unequip/stun paths that require it.
3. Use `PopupEntity` for quiet=false failure feedback.

## MUST NOT

1. Writing wielded bools without Try* (misses hand virtual items / events).
2. Using obsolete `PopupClient`.
3. Forcing wield on clients as authority.

## Related skills

- `ss14-interaction-system` — Can/Try pattern
- `ss14-virtual-items` — offhand / proxy hand blockers while wielding
- `ss14-combat-damage` — melee while wielded
- `ss14-weapons-guns` — wielded guns
- `ss14-doafter-system` — interrupted by hand changes
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — popup API preference

## Notes for agents

- Hand-change do-afters often set `BreakOnHandChange` — wielding two-handed gear interacts with that (`ss14-doafter-system`).
- Verify quiet popup paths still use `PopupEntity` when `quiet: false`.
- Unwield on stun/cuff paths via `UnwieldAll` when both hands must free.

## Antipatterns

- Calling `TryWield` in a loop without `CanWield` and spamming popups.
- Leaving virtual hand items after forced unequip without `UnwieldAll`.

## Cross-checks

- Route via `ss14-skill-router` when the symptom is ambiguous.
- Refuse invented APIs with `ss14-anti-hallucination`.
- Prefer `PopupEntity` over obsolete `PopupClient` in fail paths.
