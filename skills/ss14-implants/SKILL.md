---
name: ss14-implants
description: "SharedImplanterSystem and Fish IPC implant tests. Use when an implant, implanter, or thermal implant changes."
type: knowledge
lifecycle: active
---

# Implants

Subdermal implants are not body organs (`ss14-body`). `SharedSubdermalImplantSystem` adds/removes implant entities; `SharedImplanterSystem` drives the implanter tool (implant/draw). Mindshield and storage implants have dedicated systems.

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Implants/SharedSubdermalImplantSystem.cs` | Add/force/wipe implants |
| `Content.Shared/Implants/SharedSubdermalImplantSystem.Relays.cs` | Relays |
| `Content.Shared/Implants/SharedImplanterSystem.cs` | Implanter tool |
| `Content.Shared/Implants/ImplantedSystem.cs` | Implanted host |
| `Content.Shared/Implants/MindshieldImplantSystem.cs` | Mindshield |
| `Content.Shared/Implants/StorageImplantSystem.cs` | Storage implant |
| `Content.Shared/Implants/ReplacementImplantSystem.cs` | Replacement |
| `Content.Shared/Implants/SharedChameleonControllerSystem.cs` | Chameleon controller |

## Public API

From `SharedSubdermalImplantSystem`:

```csharp
public void AddImplants(EntityUid uid, IEnumerable<EntProtoId> implants)
public EntityUid? AddImplant(EntityUid target, EntProtoId implantId)
public void ForceImplant(EntityUid target, Entity<SubdermalImplantComponent?> implant)
public void ForceRemove(Entity<ImplantedComponent?> target, EntityUid implant)
public void WipeImplants(Entity<ImplantedComponent?> target)
```

From `SharedImplanterSystem`:

```csharp
public bool CheckSameImplant(EntityUid target, EntityUid implant)
public void TryImplant(Entity<ImplanterComponent> ent, EntityUid user, EntityUid target)
public void TryDraw(Entity<ImplanterComponent> ent, EntityUid user, EntityUid target)
public void Implant(EntityUid user, EntityUid target, Entity<ImplanterComponent> ent)
public bool CanImplant(/* ... */)
public void Draw(Entity<ImplanterComponent> ent, EntityUid user, EntityUid target)
public void SetSelectedDeimplant(Entity<ImplanterComponent?> ent, string? implant)
```

Events/messages: `AddImplantAttemptEvent`, `DeimplantChangeVerbMessage`.

## Fish-specific notes

IPC modules are **not** implants — they use `FishIpcModuleHost` (`ss14-ipc-borg-modules`). Do not claim open `#683` role-module grants as implant behavior.

## MUST

1. Add/remove via `AddImplant` / `ForceImplant` / `ForceRemove` / `WipeImplants`.
2. Gate player implanter use with `CanImplant` / `TryImplant` / `TryDraw`.
3. Keep implants distinct from organs and IPC modules.

## MUST NOT

1. Parenting implant entities under the mob without implant systems.
2. Using `TryInsertOrgan` for an implant prototype.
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
- Using obsolete `PopupClient` on implant fail; prefer `PopupEntity`.
