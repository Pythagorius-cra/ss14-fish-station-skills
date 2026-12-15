---
name: ss14-cloning
description: "CloningSystem and cloning consoles. Use when a clone pod or the mind transfer into a clone changes."
type: knowledge
lifecycle: active
---

# Cloning

Server `CloningSystem` clones bodies and copies components/equipment/storage/implants. Mind transfer into the clone follows `SharedMindSystem` (`ss14-mind`). Cloning consoles are UI over this system — they must not invent a second clone pipeline.

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Server/Cloning/CloningSystem.cs` | TryCloning / copy APIs |
| Shared cloning base if present | Shared overrides |
| Cloning console / pod components | Machine UI |
| Mind systems | Transfer after clone |

## Public API

```csharp
public override bool TryCloning(/* ... */)
public override void CloneComponents(/* overloads */)
public override void CopyEquipment(/* ... */)
public override EntityUid? CopyItem(/* ... */)
public override void CopyStorage(/* ... */)
public override void CopyImplants(/* ... */)
```

Read the exact parameter lists in `CloningSystem.cs` before calling — do not invent a `ClonePlayer` helper name.

## Fish-specific notes

IPC / species cloning must respect species body prototypes (`ss14-species`, `ss14-body`). Do not claim open loadout PRs as cloning loadout behavior. Failed clones still need mind cleanup via wipe/transfer rules.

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

## Notes for agents

- After `TryCloning`, mind move still uses `TransferTo` / related mind APIs (`ss14-mind`).
- `CopyImplants` is not a substitute for surgical organ insert (`ss14-body`).
- Cross-link `ss14-species` when clone species/doll mismatch appears.

## Antipatterns

- Copying equipment twice (CloneComponents + manual Spawn).
- Using obsolete `PopupClient` on clone fail; prefer `PopupEntity`.

## Cross-checks

- Route via `ss14-skill-router` when the symptom is ambiguous.
- Refuse invented APIs with `ss14-anti-hallucination`.
- Prefer `PopupEntity` over obsolete `PopupClient` in fail paths.
