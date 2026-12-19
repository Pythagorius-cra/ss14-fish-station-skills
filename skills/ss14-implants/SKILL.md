---
name: ss14-implants
description: "SharedImplanterSystem and Fish IPC implant tests. Use when an implant, implanter, or thermal implant changes."
type: knowledge
lifecycle: active
---

# Implants

Subdermal implants are not body organs (`ss14-body`). `SharedSubdermalImplantSystem` adds/removes implant entities; `SharedImplanterSystem` drives the implanter tool (implant/draw). Mindshield and storage implants have dedicated systems.

## Timeless rules

1. Add/remove via implant system APIs (`AddImplant` / `ForceImplant` / `ForceRemove` / `WipeImplants`).
2. Gate player implanter use with `CanImplant` / `TryImplant` / `TryDraw`.
3. Keep implants distinct from organs and from IPC modules (`FishIpcModuleHost`).
4. Do not claim open `#683` role-module grants as implant behavior.
5. Prefer `PopupEntity` for implant fails.

## How to re-verify

| Piece | Path / search |
| --- | --- |
| Add/force/wipe | `Content.Shared/Implants/SharedSubdermalImplantSystem.cs` (+ `.Relays.cs`) |
| Implanter tool | `Content.Shared/Implants/SharedImplanterSystem.cs` |
| Host / mindshield / storage / replacement / chameleon | sibling systems under `Content.Shared/Implants/` |
| Events | `rg AddImplantAttemptEvent\|Deimplant Content.Shared/Implants` |
| IPC modules ≠ implants | `ss14-ipc-borg-modules` — `FishIpcModuleHost` |

## Source of truth

| Path | Role |
| --- | --- |
| `SharedSubdermalImplantSystem.cs` | `AddImplant`, `ForceImplant`, `ForceRemove`, `WipeImplants` |
| `SharedImplanterSystem.cs` | `CanImplant`, `TryImplant`, `TryDraw`, deimplant select |
| Mindshield / storage implant systems | Specialized implant behavior |
| Body organ APIs | ≠ implants (`ss14-body`) |
| IPC module host | ≠ implants (`ss14-ipc-borg-modules`) |

## Public API (shape — re-read signatures)

```csharp
public void AddImplants(EntityUid uid, IEnumerable<EntProtoId> implants)
public EntityUid? AddImplant(EntityUid target, EntProtoId implantId)
public void ForceImplant(EntityUid target, Entity<SubdermalImplantComponent?> implant)
public void ForceRemove(Entity<ImplantedComponent?> target, EntityUid implant)
public void WipeImplants(Entity<ImplantedComponent?> target)
public bool CheckSameImplant(EntityUid target, EntityUid implant)
public void TryImplant(Entity<ImplanterComponent> ent, EntityUid user, EntityUid target)
public void TryDraw(Entity<ImplanterComponent> ent, EntityUid user, EntityUid target)
public bool CanImplant(/* ... */)
public void SetSelectedDeimplant(Entity<ImplanterComponent?> ent, string? implant)
```

## Procedures

1. **Grant** — `AddImplant` / `AddImplants` / `ForceImplant` depending on spawn vs force paths.
2. **Player tool** — `CanImplant` then `TryImplant`; draw with `TryDraw`; select deimplant target via `SetSelectedDeimplant`.
3. **Duplicates** — `CheckSameImplant` when `AllowMultipleImplants` is false.
4. **Wipe / remove** — `ForceRemove` / `WipeImplants`; never delete random children hoping they were implants.
5. **Do-after** — if present, keep implant timing on `ss14-doafter-system`; fail with `PopupEntity`.

## MUST

1. Mutate implants through the shared implant/implanter APIs.
2. Gate player use with `CanImplant` / try helpers.
3. Keep implants ≠ organs ≠ IPC modules.

## MUST NOT

1. Parenting implant entities under the mob without implant systems.
2. Using organ insert APIs for an implant prototype.
3. Client-authoritative implant grants.

## Related skills


- `ss14-body` — organs ≠ implants
- `ss14-storage` — storage implant containers
- `ss14-mind` — mindshield / antag interactions
- `ss14-ipc-borg-modules` — modules ≠ implants
- `ss14-doafter-system` — implant do-afters if present
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — open PR / implant myths

## Antipatterns

- Wiping implants by deleting random child entities.
- Skipping `CheckSameImplant` and stacking duplicates incorrectly.
