---
name: ss14-verbs
description: "SharedVerbSystem and AlternativeVerb as HandOfferSystem adds it. Use when a right-click or alt-click verb is added."
type: knowledge
lifecycle: active
---

# Verbs

`SharedVerbSystem` collects and executes context verbs. HandOffer adds an `AlternativeVerb` (`ss14-interaction-system` / bugfix patterns). Force-make ghost role verbs are admin-only (`ss14-ghost-roles`).

## Timeless rules

1. Add verbs by raising/subscribing verb get events; execute via `ExecuteVerb` or verb `Act`.
2. Use the correct verb type (`AlternativeVerb` vs activation verbs); keep admin-only verbs behind admin flags.
3. Do not run verb `Act` on the client as the only authority for inventory moves (`ss14-fish-ecs-systems`).
4. Do not use `force: true` `GetLocalVerbs` in normal gameplay; honor `MenuVisibilityEvent`.
5. Prefer `PopupEntity` in verb fail paths (obsolete `PopupClient` forbidden).

## How to re-verify

| Topic | Path / search |
| --- | --- |
| Get / execute | `Content.Shared/Verbs/SharedVerbSystem.cs` — `GetLocalVerbs`, `ExecuteVerb` |
| Verb types | `Content.Shared/Verbs/` — `Verb`, `AlternativeVerb`, categories |
| HandOffer example | `Content.Shared/_Fish/Hands/HandOfferSystem` |
| Visibility | `MenuVisibilityEvent` / `MenuVisibility` |
| Admin make-role | `ss14-ghost-roles` verb systems |

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Verbs/SharedVerbSystem.cs` | Get/execute verbs |
| Verb type definitions under `Content.Shared/Verbs/` | `Verb`, `AlternativeVerb`, categories |
| `Content.Shared/_Fish/Hands/HandOfferSystem` | AlternativeVerb example |
| Admin verb systems | Force ghost role verbs |

## Public API

```csharp
public SortedSet<Verb> GetLocalVerbs(EntityUid target, EntityUid user, Type type, bool force = false)
public SortedSet<Verb> GetLocalVerbs(EntityUid target, EntityUid user, List<Type> types, bool force = false)
public SortedSet<Verb> GetLocalVerbs(EntityUid target, EntityUid user, List<Type> types, /* visibility */)
public virtual void ExecuteVerb(Verb verb, EntityUid user, EntityUid target, bool forced = false)
```

`MenuVisibilityEvent` / `MenuVisibility` control which verbs appear for a target position.

## Fish-specific notes

HandOffer verb must keep server authority for offer accept (`ss14-fish-ecs-systems`). Do not execute gameplay verbs solely on the client. Prefer `PopupEntity` in verb fail paths.

## MUST

1. Add verbs by raising/subscribing verb get events; execute via `ExecuteVerb` or verb `Act`.
2. Use the correct verb type (`AlternativeVerb` vs activation verbs).
3. Keep admin-only verbs behind admin flags.

## MUST NOT

1. Running verb `Act` on the client as the only authority for inventory moves.
2. Using `force: true` GetLocalVerbs in normal gameplay.
3. Duplicating access checks poorly — call `IsAllowed` where machines need it (`ss14-access`).

## Related skills


- `ss14-interaction-system` — HandOffer
- `ss14-examine` — info verbs
- `ss14-ghost-roles` — admin make-role verbs
- `ss14-verbs` — context menu
- `ss14-bugfix-patterns` — HandOffer fix shape
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent verb APIs

## Notes for agents

- `MenuVisibilityEvent` can hide verbs the player should not see — respect it for admin-only verbs.
- HandOffer `AlternativeVerb` must stay server-authoritative for accept (`ss14-fish-ecs-systems`).
- Cross-link `ss14-bugfix-patterns` for HandOffer fix shapes.

## Antipatterns

- Verbs that teleport items without storage/hand APIs.
- Silent failures without `PopupEntity`.

## Cross-checks

- Route via `ss14-skill-router` when the symptom is ambiguous.
- Refuse invented APIs with `ss14-anti-hallucination`.
- Prefer `PopupEntity` over obsolete `PopupClient` in fail paths.
