---
name: ss14-zombies
description: "SharedZombieSystem and the Sunrise zombie action partial. Use when infection or a zombie action changes."
type: knowledge
lifecycle: active
---

# Zombies

`SharedZombieSystem` is the shared infection layer. Server `ZombieSystem` (+ `.Transform`) applies zombification. Round rules that spawn outbreaks are `ZombieRuleSystem` under `ss14-game-rules`. Sunrise adds ability/action partials.

## Timeless rules

1. Zombify through `ZombifyEntity`; reverse with `UnZombify` when curing is supported — no second infection pipeline.
2. Keep status/faction changes on the zombie systems — not ad-hoc faction string edits.
3. Coordinate outbreak start with `ZombieRuleSystem` / `GameTicker` APIs (`ss14-game-rules`).
4. `PendingZombieComponent` is incubation — not already fully zombified; mind/antag hooks follow `ss14-mind`.
5. Prefer `PopupEntity` for infection notices (obsolete `PopupClient` forbidden).

## How to re-verify

| Topic | Path / search |
| --- | --- |
| Shared layer | `Content.Shared/Zombies/SharedZombieSystem.cs` |
| Comps / events | `ZombieComponent`, `PendingZombieComponent`, `ZombieImmuneComponent`, `ZombieEvents.cs` |
| Server transform | `Content.Server/Zombies/ZombieSystem.Transform.cs` — `ZombifyEntity` |
| Cure / reverse | `ZombieSystem.UnZombify` |
| Round rule | `Content.Server/GameTicking/Rules/ZombieRuleSystem.cs` |
| Sunrise actions | `Content.Shared/_Sunrise/Zombies/SharedZombieSystem.Actions.cs`, server abilities partial |

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Zombies/SharedZombieSystem.cs` | Shared zombie base |
| `Content.Shared/Zombies/ZombieComponent.cs` | Zombie state |
| `Content.Shared/Zombies/PendingZombieComponent.cs` | Incubation |
| `Content.Shared/Zombies/ZombieImmuneComponent.cs` | Immunity |
| `Content.Shared/Zombies/IncurableZombieComponent.cs` | Incurable flag |
| `Content.Shared/Zombies/ZombieEvents.cs` | Shared events |
| `Content.Server/Zombies/ZombieSystem.cs` | Server + `UnZombify` |
| `Content.Server/Zombies/ZombieSystem.Transform.cs` | `ZombifyEntity` |
| `Content.Server/Zombies/NonSpreaderZombieComponent.cs` | No-spread variant |
| `Content.Server/GameTicking/Rules/ZombieRuleSystem.cs` | Round rule |
| `Content.Shared/_Sunrise/Zombies/SharedZombieSystem.Actions.cs` | Sunrise actions |
| `Content.Server/_Sunrise/Zombies/ZombieSystem.Abilities.cs` | Sunrise abilities |
| `Content.Shared/EntityEffects/Effects/ZombieEntityEffectsSystem.cs` | Chem/effect path |
| `Content.Shared/Roles/Components/ZombieRoleComponent.cs` | Role marker |

## Public API

From `ZombieSystem` / transform partial:

```csharp
public void ZombifyEntity(EntityUid target, MobStateComponent? mobState = null)
public bool UnZombify(EntityUid source, EntityUid target, ZombieComponent? zombiecomp)
```

Server constants on `ZombieSystem`:

- `Faction` = `"Zombie"` (`ProtoId<NpcFactionPrototype>`)
- `ProtectiveSlots` — `SlotFlags` used for infection protection checks

Shared layer initializes subscriptions; do not invent a second `Infect` public API name without reading current methods.

## Fish-specific notes

Fish does not replace `ZombifyEntity`. Coordinate cures with `ss14-medical` / `ss14-status-effects`. Mind/antag hooks must follow `ss14-mind` when a player becomes a zombie mid-round.

## MUST

1. Zombify through `ZombifyEntity`; reverse with `UnZombify` when curing is supported.
2. Keep status/faction changes on the zombie systems, not ad-hoc faction string edits.
3. Coordinate outbreak start with `ZombieRuleSystem` / `GameTicker` APIs.

## MUST NOT

1. Implementing a second infection pipeline beside `SharedZombieSystem` / `ZombieSystem`.
2. Client-authoritative zombification.
3. Claiming open PRs as merged zombie features.

## Related skills


- `ss14-game-rules` — `ZombieRuleSystem`, `GameTicker`
- `ss14-medical` — cure / damage interaction
- `ss14-mind` — mind transfer / antag
- `ss14-status-effects` — pending infection effects
- `ss14-species` — species immunity edge cases
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent zombie APIs

## Antipatterns

- Forgetting mind/antag hooks when a player zombifies.
- Ignoring Sunrise action partials for zombie abilities.
- Treating `PendingZombieComponent` as already fully zombified.
- Using `PopupClient` for infection notices; prefer `PopupEntity`.
