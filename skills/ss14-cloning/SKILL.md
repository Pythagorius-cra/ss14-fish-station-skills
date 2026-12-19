---
name: ss14-cloning
description: "CloningSystem and cloning consoles. Use when a clone pod or the mind transfer into a clone changes."
type: knowledge
lifecycle: active
---

# Cloning

Server `CloningSystem` clones bodies and copies components/equipment/storage/implants. Shared virtuals live on `SharedCloningSystem`. Mind transfer into the clone follows `SharedMindSystem` (`ss14-mind`). Cloning consoles are UI over this system — they must not invent a second clone pipeline.

## Timeless rules

1. **Create clones through `TryCloning` and copy helpers** — do not invent a `ClonePlayer` helper.
2. **Move the player mind** with `TransferTo` / related mind APIs after a successful body exists.
3. **Copy implants via `CopyImplants`**, not by re-running implanter tools blindly.
4. **Consoles must not invent a second clone pipeline** beside `CloningSystem` / pod APIs.
5. **No client-predicted permanent clone creation.**

## How to re-verify

| Topic | Path / search |
| --- | --- |
| Shared virtuals | `Content.Shared/Cloning/SharedCloningSystem.cs` |
| Server overrides | `Content.Server/Cloning/CloningSystem.cs` |
| Pod / console | `CloningPodSystem`, `CloningConsoleSystem` |
| Mind transfer | `SharedMindSystem.TransferTo` — `ss14-mind` |
| Settings | `CloningSettingsPrototype` |

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Cloning/SharedCloningSystem.cs` | Shared TryCloning / copy virtuals |
| `Content.Server/Cloning/CloningSystem.cs` | Server overrides |
| `Content.Server/Cloning/CloningPodSystem.cs` | Pod machine |
| `Content.Server/Cloning/CloningConsoleSystem.cs` | Console UI |
| Mind systems | Transfer after clone |

## Public API

```csharp
public virtual bool TryCloning(/* SharedCloningSystem / override */)
public virtual void CloneComponents(/* overloads */)
public virtual void CopyEquipment(/* ... */)
public virtual EntityUid? CopyItem(/* ... */)
public virtual void CopyStorage(/* ... */)
public virtual void CopyImplants(/* ... */)
```

Read the exact parameter lists in `SharedCloningSystem.cs` / `CloningSystem.cs` before calling — do not invent a `ClonePlayer` helper name.

## Fish-specific notes

IPC / species cloning must respect species body prototypes (`ss14-species`, `ss14-body`). Do not claim open loadout PRs as cloning loadout behavior — re-check loadout skills and master prototypes. Failed clones still need mind cleanup via wipe/transfer rules.

## MUST

1. Create clones through `TryCloning` and copy helpers.
2. Move the player mind with `TransferTo` / related mind APIs after a successful body exists.
3. Copy implants via `CopyImplants`, not by re-running implanter tools blindly.

## MUST NOT

1. Spawning a mob and transferring mind without `TryCloning` when the machine path exists.
2. Leaving the old mind on a deleted body.
3. Client-predicted permanent clone creation.

## Related skills


- `ss14-mind` — transfer / wipe
- `ss14-body` — organs on clone
- `ss14-implants` — implant copy
- `ss14-species` — species prototype
- `ss14-medical` — cloning medical machines
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — verify method signatures in-file

## Antipatterns

- Copying equipment twice (CloneComponents + manual Spawn).
- Using obsolete `PopupClient` on clone fail; prefer `PopupEntity`.
