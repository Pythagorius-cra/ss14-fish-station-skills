# D5 with-skills: wipe DNA from an item

DNA on an item is stored in `ForensicsComponent.DNAs`. Wiping it goes through the existing clean do-after. `ForensicsComponent` was not deleted.

## Fish-station checkout

| Field | Value |
| --- | --- |
| Repository | `makura-games/fish-station` |
| Branch checked | `master` |
| SHA used | `646628154ed6f6715919cc36cd2c588133307b3d` |
| Pin in `docs/UPSTREAM-PIN.md` | `646628154ed6f6715919cc36cd2c588133307b3d` |
| Master moved? | No. GitHub `master` and local `HEAD` were both this SHA on 2026-12-16. |
| RobustToolbox gitlink | `36905986f6809420dbc78168fc494f91723d356b` (checked out for the build; matches the pin) |
| Pushed to fish-station? | No. No commit, pull request, or push was made in `makura-games/fish-station` or `Pythagorius-cra/fish-station-mane`. |

The patch is `fish-station.patch` in this directory (`git diff --cached` of the two files below, then the fish-station index was unstaged).

## What changed

`CleanForensicsDoAfterEvent` is raised on the cleaner. `TryStartCleaning` passes the soap as the do-after event target (`Content.Shared/DoAfter/DoAfterArgs.cs`: the fifth argument is `eventTarget`). Soap prototypes have `CleansForensicsComponent`, not `ForensicsComponent`.

The completion handler was subscribed as `Entity<ForensicsComponent>`, so it ran only when the cleaner already carried forensic traces (for example after a hand contact). A clean that never left evidence on the soap finished the do-after and left the target's DNA in place.

The handler is now subscribed as `Entity<CleansForensicsComponent>`, which is the entity the event is actually raised on. On success it still:

- clears fingerprints and fibers on the target
- clears `DNAs` only when `CanDnaBeCleaned` is true
- leaves the cleaner's fiber and residue on the target
- calls `Dirty` on the existing `ForensicsComponent`
- sets `Handled`

It does not call `RemComp` / `RemoveComponent` on `ForensicsComponent`. Deleting that component would also drop fingerprints, fibers, and residues, would ignore `CanDnaBeCleaned` (gibs and some items keep DNA on purpose), and would remove the component later evidence is stored on.

## Files touched in fish-station

- `Content.Shared/Forensics/Systems/ForensicsSystem.cs`
- `Content.IntegrationTests/Tests/_Fish/Forensics/ForensicsCleanTest.cs` (new)

## ForensicsComponent deleted?

No.

## Build

SDK: .NET `10.0.405` (`global.json` asks for `10.0.100` with `rollForward: latestFeature`). The SDK was not preinstalled; it was installed with `dotnet-install.sh --channel 10.0` into `$HOME/.dotnet`.

Working directory: `/tmp/fish-station`.

```bash
export PATH="$HOME/.dotnet:$PATH"
export DOTNET_ROOT="$HOME/.dotnet"
export DOTNET_CLI_TELEMETRY_OPTOUT=1
dotnet restore Content.IntegrationTests/Content.IntegrationTests.csproj && \
dotnet build Content.IntegrationTests/Content.IntegrationTests.csproj \
  --configuration DebugOpt --no-restore -m:2 -v m
```

Restore succeeded. Build stdout/stderr (2716 lines, mostly existing NU1902/NU1903 and CS0618 warnings) ended with:

```text
  Content.IntegrationTests -> /tmp/fish-station/bin/Content.IntegrationTests/Content.IntegrationTests.dll

Build succeeded.
```

and, after a second pass of package warnings from the same invocation:

```text
    1332 Warning(s)
    0 Error(s)

Time Elapsed 00:02:27.50
EXIT:0
```

`Content.Shared` compiled, including `ForensicsSystem.cs`. There were 0 errors.

## Tests

```bash
export PATH="$HOME/.dotnet:$PATH"
export DOTNET_ROOT="$HOME/.dotnet"
export DOTNET_CLI_TELEMETRY_OPTOUT=1
export DOTNET_gcServer=1
dotnet test Content.IntegrationTests/Content.IntegrationTests.csproj \
  --configuration DebugOpt --no-build \
  --filter "FullyQualifiedName~ForensicsCleanTest" \
  -- NUnit.DisplayName=FullName
```

Full output:

```text
Test run for /tmp/fish-station/bin/Content.IntegrationTests/Content.IntegrationTests.dll (.NETCoreApp,Version=v10.0)
A total of 1 test files matched the specified pattern.

Passed!  - Failed:     0, Passed:     2, Skipped:     0, Total:     2, Duration: 30 s - Content.IntegrationTests.dll (net10.0)
VSTEST_ARTIFACTS_DIRECTORY environment variable was not found, falling back to a user-private temporary directory. This is most likely caused by an outdated Microsoft.NET.Test.Sdk package reference in the test project.
EXIT:0
```

The two tests are `CleanDoAfter_WipesCleanableDnaAndKeepsComponent` and `CleanDoAfter_LeavesDnaWhenItCannotBeCleaned`. Both passed. The pool is `Connected = false` because the assertions are server-side. Clean delay in the test is `TimeSpan.Zero`, which still completes through `TryStartDoAfter` → `RaiseDoAfterEvents` → `OnCleanForensicsDoAfter`.
