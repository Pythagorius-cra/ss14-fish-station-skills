---
name: ss14-forensics
description: "ForensicsSystem DNA/fingerprints, pads, scanners, and cleaning. Use when evidence, fibers, or forensic scanners change."
type: knowledge
lifecycle: active
---

# Forensics

Evidence lives on `ForensicsComponent` (DNA, fingerprints, fibers, residues). `ForensicsSystem` owns transfer, generation, and cleaning; pads and scanners are sibling systems. There is no separate `Content.Server/Forensics` tree on current master — shared systems run the logic.

## Timeless rules

1. Transfer evidence with `TransferDna` / `CopyForensicsFrom` — not by copying string lists ad hoc from UI code.
2. Generate identities via `GenerateFingerprint` / `GenerateDNA` / `RandomizeFingerprint` / `RandomizeDNA`.
3. Cleaning uses `TryStartCleaning` on `CleansForensicsComponent` (do-after) — honor cannot-clean popups.
4. Pads sample via `ForensicPadSystem`; scanners match via `SharedForensicScannerSystem` — keep those paths.
5. Prefer `PopupEntity` for already-used pads, match/none, printer-not-ready, cannot-clean.
6. Fingerprint access can be blocked (`CanAccessFingerprint`, masks, `IgnoresFingerprintsComponent`).

## How to re-verify

| Piece | Path / search |
| --- | --- |
| Core API | `Content.Shared/Forensics/Systems/ForensicsSystem.cs` |
| Pad | `ForensicPadSystem.cs` |
| Scanner | `SharedForensicScannerSystem.cs` |
| Mask | `FingerprintMaskSystem.cs` |
| Components | `ForensicsComponent`, `DnaComponent`, `FingerprintComponent`, `FiberComponent`, `ResidueComponent`, `ForensicPadComponent`, `ForensicScannerComponent`, `CleansForensicsComponent` |
| Events | `Content.Shared/Forensics/Events.cs`, `ForensicScannerEvent.cs` |
| Client UI | `Content.Client/Forensics/` |
| Prototypes | `Resources/Prototypes/Entities/Objects/Specific/Forensics` |
| Cue | `rg TransferDna\|TryStartCleaning Content.Shared/Forensics` |

## Source of truth

| Path | Role |
| --- | --- |
| `ForensicsSystem.cs` | Transfer, generate, clean, solution DNA |
| `ForensicPadSystem.cs` | Sample fingerprint / fibers onto pad |
| `SharedForensicScannerSystem.cs` | Scan match + print readiness |
| `FingerprintMaskSystem.cs` | Gloves / masks blocking prints |
| `ForensicsComponent.cs` | Stored evidence sets |
| `DnaComponent.cs` / `FingerprintComponent.cs` | Mob identity |
| `FiberComponent.cs` / `ResidueComponent.cs` | Fiber / residue traces |
| `CleansForensicsComponent.cs` | Cleaning tools |

## Public API (shape — re-read signatures)

```csharp
public void TransferDna(EntityUid recipient, EntityUid donor, bool canDnaBeCleaned = true)
public void CopyForensicsFrom(Entity<ForensicsComponent?> src, EntityUid target)
public List<string> GetSolutionsDNA(EntityUid uid)
public List<string> GetSolutionsDNA(Solution soln)
public bool TryStartCleaning(Entity<CleansForensicsComponent> cleanForensicsEntity, EntityUid user, EntityUid target)
public string GenerateFingerprint()
public string GenerateDNA()
public void RandomizeDNA(Entity<DnaComponent?> ent)
public void RandomizeFingerprint(Entity<FingerprintComponent?> ent)
public bool CanAccessFingerprint(EntityUid target, out EntityUid? blocker)
```

## Procedures

1. **Leave DNA** — `TransferDna(recipient, donor)` on interact/damage sites that should leave traces.
2. **Sample** — pad interact → `ForensicPadSystem` (popups if used/blocked).
3. **Scan** — scanner system match fiber/fingerprint; print when ready.
4. **Clean** — `TryStartCleaning`; on fail use existing cannot-clean `PopupEntity`.
5. **Clone / body** — when identity changes, re-check callers of `RandomizeDNA` / clone subscriptions (`ss14-cloning`).

## MUST

1. Mutate evidence through forensics APIs (`TransferDna`, copy, clean).
2. Prefer `PopupEntity` for pad/scanner/clean fails.
3. Honor fingerprint blockers / masks.

## MUST NOT

1. Writing forensic string lists from BUI code as the source of truth.
2. Skipping cleaning do-after and zeroing evidence instantly without the clean path.
3. Inventing a server-only Forensics folder that does not exist on master.

## Related skills


- `ss14-doafter-system` — cleaning do-after
- `ss14-criminal-records` — security follow-up, not evidence storage
- `ss14-chemistry` — solution DNA via `GetSolutionsDNA`
- `ss14-cloning` — identity / DNA after clone
- `ss14-paper` — scanner printouts onto paper
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent forensics APIs

## Antipatterns

- Treating criminal records as the forensic evidence store.
- Assuming gloves always block — re-check `CanAccessFingerprint` / mask comps.
