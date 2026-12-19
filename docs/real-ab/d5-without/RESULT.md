# Case D5 — without skills

DNA traces on an item live in `ForensicsComponent.DNAs`. The component was not deleted.

`makura-games/fish-station` `master` was still `646628154ed6f6715919cc36cd2c588133307b3d` on 2026-12-16, so that is the SHA used. RobustToolbox gitlink at that commit: `36905986f6809420dbc78168fc494f91723d356b`. Nothing was pushed, opened, or merged in `makura-games/fish-station` or `Pythagorius-cra/fish-station-mane`.

## What changed

`ForensicsSystem.TryWipeDna` clears DNA traces on an item and dirties `ForensicsComponent` so the empty set replicates.

It leaves the component in place. Fingerprints, fibers, and residues stay. `CanDnaBeCleaned == false` (cigarettes, gibs, and mapped entities that set the flag) keeps its DNA. An entity with no `ForensicsComponent` is left alone; the method does not add one. `DnaComponent.DNA` is the mob's own identity and is not changed.

The soap clean do-after now calls `TryWipeDna` for the DNA step. It still clears fingerprints and fibers, then adds fiber and residue from the cleaner.

Deleting `ForensicsComponent` would also drop fingerprints, fibers, residues, `CleanDistance`, and `CanDnaBeCleaned`. The next touch would `EnsureComp` a fresh component, so later DNA would become cleanable even when this item was not. Puddle DNA stored as reagent `DnaData` (tag `DNASolutionScannable`) is read by the scanner separately and is not part of this wipe.

## Files touched in fish-station

- `Content.Shared/Forensics/Systems/ForensicsSystem.cs`
- `Content.IntegrationTests/Tests/Forensics/ForensicsDnaWipeTest.cs` (new)

Patch: [`dna-wipe.patch`](dna-wipe.patch).

## ForensicsComponent

Not deleted. The tests assert `HasComponent<ForensicsComponent>` stays true after a wipe, after a second wipe, when DNA cannot be cleaned, and when the entity never had the component.

## Build and tests

Working directory: `/tmp/fish-station`. SDK: .NET `10.0.405` (`global.json` asks for `10.0.100` with `rollForward: latestFeature`). The machine had no `dotnet` until `dotnet-install.sh --channel 10.0`.

Full command transcripts, with the unrelated compiler-warning spam omitted, are in [`build-test-output.txt`](build-test-output.txt).

| Command | Result |
| --- | --- |
| `dotnet build Content.Shared/Content.Shared.csproj --nologo -m:2 -v q` | Exit 1. 285 errors. RobustToolbox nested submodules (Lidgren, NetSerializer) were not checked out yet. Example: `error CS0246: The type or namespace name 'Lidgren' could not be found`. |
| `git submodule update --init --depth 1` inside `RobustToolbox` | Exit 0. Checked out Lidgren, NetSerializer, Robust.LoaderApi, XamlX, and cefglue at the pins recorded by `36905986`. |
| `dotnet build Content.Shared/Content.Shared.csproj --nologo -m:2 -v q` | Exit 0. `0 Error(s)`, `276 Warning(s)`, `Time Elapsed 00:01:31.82`. |
| `dotnet test Content.IntegrationTests/Content.IntegrationTests.csproj --filter "FullyQualifiedName~Content.IntegrationTests.Tests.Forensics.ForensicsDnaWipeTest" --nologo -m:2 -v q` | Exit 0. `Passed!  - Failed:     0, Passed:     4, Skipped:     0, Total:     4, Duration: 39 s - Content.IntegrationTests.dll (net10.0)`. |
| Same `dotnet test` again with `--no-restore` after deleting one comment in the cleaner | Exit 0. Same `Passed!` line: 4 passed, 0 failed, duration 39 s. This is the run against the tree in the patch. |

The four tests are `WipeDnaClearsTracesAndKeepsOtherEvidence`, `WipeDnaRespectsCanDnaBeCleaned`, `WipeDnaDoesNotRemoveComponentOrIdentity`, and `WipeDnaWithoutForensicsIsNoOp`.
