---
name: ss14-body
description: "BodySystem organ relay and Starlight surgery organs. Use when a limb, organ, or body prototype changes."
type: knowledge
lifecycle: active
---

# Body and organs

`BodySystem` (+ Compatibility / Relay / Sunrise partials) owns organ graphs on `BodyComponent`. Surgery UI and medical healing are `ss14-medical`. Implants are not organs — see `ss14-implants`.

## Timeless rules

1. **Mutate organs through `TryInsertOrgan` / `TryRemoveOrgan` / enumerate APIs**, not by deleting random child entities or hand-parenting under the mob.
2. **Use `RelayEvent`** so clothing/damage listeners on organs still fire via `BodyRelayedEvent`.
3. **Implants ≠ organs.** IPC breathing is not fixed by deleting Respirator organs from YAML (`ss14-ipc-borg-modules`).
4. **Server owns organ insert/remove** — no client-only organ deletion.
5. **Open role-module organ grants are draft** until merged — re-check `gh pr view 683 -R makura-games/fish-station`.

## How to re-verify

| Topic | Path / search |
| --- | --- |
| Enumerate organs | `Content.Shared/Body/BodySystem.cs` |
| Relay | `Content.Shared/Body/BodySystem.Relay.cs` — `RelayEvent`, `BodyRelayedEvent` |
| Insert/remove | `Content.Shared/_Sunrise/Body/BodySystem.Sunrise.cs` |
| Surgery | `Content.Shared/_Starlight/Medical/Surgery/` — `SharedSurgerySystem*` |
| IPC asphyxiation | `ss14-ipc-borg-modules` |
| Open role modules | `gh pr view 683 -R makura-games/fish-station` (**draft** while open) |

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Body/BodySystem.cs` | Enumerate organs |
| `Content.Shared/Body/BodySystem.Relay.cs` | Relay events to organs |
| `Content.Shared/Body/BodySystem.Compatibility.cs` | Compat organ queries |
| `Content.Shared/_Sunrise/Body/BodySystem.Sunrise.cs` | Insert/remove organ API |
| `Content.Shared/Body/BodyComponent.cs` | Body root |
| `Content.Shared/Body/OrganComponent.cs` | Organ marker |
| `Content.Shared/Body/InitialBodySystem.cs` | Initial body setup |
| `Content.Shared/Body/DetachableOrganSystem.cs` | Detachable organs |
| `Content.Shared/Body/GibbableOrganSystem.cs` | Gib organs |
| `Content.Shared/Body/HandOrganSystem.cs` | Hand organs |
| `Content.Shared/Body/OrganRelationSystem.cs` | Parent/child relations |
| `Content.Shared/Body/SharedVisualBodySystem.cs` | Visual body |
| `Content.Shared/_Starlight/Medical/Surgery/` | Starlight surgery |

## Public API

From `BodySystem` / Sunrise partial:

```csharp
public IEnumerable<Entity<OrganComponent,T>> EnumerateOrgans<T>(Entity<BodyComponent?> body) where T : IComponent
public IEnumerable<Entity<OrganComponent, T>> EnumerateOrgans<T>(Entity<BodyComponent?> body, EntityQuery<T> query) where T : IComponent
public bool TryGetOrganWithComponent<TComp>(Entity<BodyComponent?> body, out Entity<TComp> organ)
public bool CanInsertOrgan(Entity<BodyComponent?> body, Entity<OrganComponent?> organ)
public bool TryInsertOrgan(Entity<BodyComponent?> body, Entity<OrganComponent?> organ, bool force = false)
public bool TryRemoveOrgan(/* Sunrise overloads */)
public void RelayEvent<T>(Entity<BodyComponent> ent, ref T args) where T : struct
public void RelayEvent<T>(Entity<BodyComponent> ent, T args) where T : class
```

`BodyRelayedEvent<TEvent>` wraps body + args for organ subscribers. Re-confirm overload names with `rg "public bool Try" Content.Shared/_Sunrise/Body/BodySystem.Sunrise.cs` before inventing helpers such as plural `TryGetOrgansWithComponent`.

## Fish-specific notes

IPC does not “fix breathing” by removing Respirator organs from YAML — IPC zeroes asphyxiation damage instead (`ss14-ipc-borg-modules`). Search `_Fish/DmArena` for dormant-body components before asserting names. Do not claim open PR `#683` role-module organ grants as merged.

## MUST

1. Mutate organs through `TryInsertOrgan` / `TryRemoveOrgan` / enumerate APIs, not by deleting random child entities.
2. Keep Sunrise surgery partials in mind when touching shared body.
3. Use `RelayEvent` so clothing/damage listeners on organs still fire.

## MUST NOT

1. Removing Respirator from IPC YAML to “fix breathing”.
2. Confusing implants with organs.
3. Client-only organ deletion or insert.

## Related skills


- `ss14-medical` — health analyzer, surgery, welding heal
- `ss14-species` — species body prototypes
- `ss14-chemistry` — metabolizer organs / reagents
- `ss14-implants` — subdermal implants ≠ organs
- `ss14-ipc-borg-modules` — IPC asphyxiation / modules
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent body APIs
- `ss14-bugfix-patterns` — merged fix shapes when body bugs overlap cuffs/combat

## Antipatterns

- Breaking body relay events used by clothing/damage.
- Hand-parenting an organ entity under the mob without `TryInsertOrgan`.
- Treating `VisualBodyComponent` sprite edits as organ surgery.
