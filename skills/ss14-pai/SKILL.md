---
name: ss14-pai
description: "PAISystem and the Fish Syndicate pAI shop. Use when a personal AI or its programs change."
type: knowledge
lifecycle: active
---

# pAI

Personal AI devices are `PAISystem`. Fish Syndicate pAI medical/shop behavior is `SharedSyndicatePaiSystem` / `SyndicatePaiSystem` — check the entity prototype before editing vanilla PAI.

## Timeless rules

1. Shut down vanilla PAI with `PAITurningOff` when wiping the device; then mind wipe via `ss14-mind`.
2. Use syndicate inject/select APIs for Fish medical PAI — not ad-hoc solution dumps.
3. Imprint / carrier checks via `TryImprintMaster` / `TryGetCarrier` / `IsHeldByOwner`.
4. Do not expose syndicate unlocks on civilian PAI prototypes.
5. Empty PAI ghost-role takeover still goes through `ss14-ghost-roles`.

## How to re-verify

| Piece | Path / search |
| --- | --- |
| Vanilla on/off | `Content.Server/PAI/PAISystem.cs` — `PAITurningOff` |
| Component | `Content.Shared/PAI/PAIComponent.cs` |
| Syndicate medical API | `Content.Shared/_Fish/PAI/SharedSyndicatePaiSystem.cs` |
| Server / auto dispenser | `Content.Server/_Fish/PAI/SyndicatePaiSystem*.cs` |
| Comps / UI / events | `Content.Shared/_Fish/PAI/` |
| Client BUI | `Content.Client/_Fish/PAI/` |
| Unlock fields | `rg MedicalUnlocked\|AutoDispenserUnlocked Content.Shared/_Fish/PAI` |

## Source of truth

| Path | Role |
| --- | --- |
| `PAISystem.cs` | Vanilla on/off (`PAITurningOff`) |
| `PAIComponent.cs` | Vanilla PAI state |
| `SharedSyndicatePaiSystem.cs` | Inject / select / imprint / carrier |
| `SyndicatePaiSystem*.cs` | Server + auto dispenser |
| Client `_Fish/PAI/` | Syndicate BUI |
| Ghost role empty PAI | `ss14-ghost-roles` |

## Public API (shape — re-read signatures)

```csharp
public void PAITurningOff(EntityUid uid)
public bool TryInjectOwner(Entity<SyndicatePaiComponent> ent, EntityUid user, bool quiet = false)
public bool CanInjectOwner(/* ... */)
public bool TrySelectReagent(/* ... */)
public bool TrySetTransferAmount(/* ... */)
public bool TryGetManualHypo / TryGetAutoHypo / TryGetHypo / TryGetAnalyzer / TryGetOwnerTarget
public bool IsHeldByOwner(/* ... */)
public bool TryGetCarrier(EntityUid pai, out EntityUid? carrier)
public void TryImprintMaster(/* ... */)
```

## Procedures

1. **Wipe device** — `PAITurningOff`, then mind wipe paths (`ss14-mind`); never leave a mind in a deleted PAI.
2. **Syndicate inject** — `CanInjectOwner` then `TryInjectOwner`; honor `quiet` / `PopupEntity`.
3. **Reagent UI** — `TrySelectReagent` / `TrySetTransferAmount`; resolve hypo/analyzer via TryGet* helpers.
4. **Ownership** — `TryImprintMaster`, `TryGetCarrier`, `IsHeldByOwner` before medical actions.
5. **Empty PAI** — ghost-role open/close through `GhostRoleSystem` — not a custom takeover (`ss14-ghost-roles`).

## MUST

1. `PAITurningOff` before mind wipe paths that require it.
2. Syndicate medical via shared APIs + quiet/`PopupEntity` discipline.
3. Carrier/imprint checks before inject.

## MUST NOT

1. Treating PAI as a ghost role grant without `GhostRoleSystem`.
2. Wiping mind without the PAI off path.
3. Copying syndicate reagent unlocks onto non-syndicate prototypes.

## Related skills


- `ss14-mind` — mind transfer / wipe
- `ss14-ghost-roles` — empty PAI roles
- `ss14-chemistry` — reagents in hypo reservoirs
- `ss14-medical` — analyzer / hypo behavior
- `ss14-ipc-borg-modules` — modules ≠ PAI programs
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent PAI APIs

## Antipatterns

- Leaving a player mind in a deleted PAI entity.
- Calling `TryInjectOwner` without `CanInjectOwner`.
