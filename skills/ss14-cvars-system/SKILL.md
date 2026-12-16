---
name: ss14-cvars-system
description: "FishCVars registration and the flags on fish.casing_despawn_seconds, achievements, CRT, and aghost. Use when adding a tunable in Content.Shared/_Fish/CCVars/FishCVars.cs."
type: knowledge
lifecycle: active
---

# CVars

## Timeless rules

1. Fish gameplay knobs that share the `fish.*` prefix live on `[CVarDefs]` class **`FishCVars`** in `Content.Shared/_Fish/CCVars/FishCVars.cs`, namespace `Content.Shared.CCVar`.
2. Performance Guardian knobs are a **separate** `[CVarDefs]` class **`FishCCVars`** under `Content.Shared/_Fish/PerformanceGuardian/` with config prefix **`pg.`** — never `fish.pg_*`, never stuffed into `FishCVars`.
3. `CVarDef.Create` names are **global**. Do not register the same string twice.
4. Choose flags by who must read the value: server-only mutation → `SERVERONLY`; client UI needs the value → `REPLICATED` (often with `SERVER`); client preference → `CLIENTONLY | ARCHIVE`; admin-tunable server preference → add `ARCHIVE`.
5. A CVar copied onto a component at mark time does **not** retune already-created entities unless code re-reads it.

Read with `IConfigurationManager`:

```csharp
[Dependency] private IConfigurationManager _cfg = default!;

var seconds = _cfg.GetCVar(FishCVars.CasingDespawnSeconds);
var pgOn = _cfg.GetCVar(FishCCVars.PgEnabled);
```

## How to re-verify

| What | Path / search |
| --- | --- |
| All `fish.*` fields | `Content.Shared/_Fish/CCVars/FishCVars.cs` — `rg 'CVarDef.Create\\(\"fish\\.'` |
| All `pg.*` fields | `Content.Shared/_Fish/PerformanceGuardian/FishCCVars*.cs` — `rg 'CVarDef.Create\\(\"pg\\.'` |
| Who consumes casing CVar | `MarkSpent` / `DespawnSeconds` under `Content.Shared/_Fish/Weapons/Casings/` |
| Handcuff breakout is **not** a CVar | `HandcuffComponent.BreakoutTime` + prototype `breakoutTime` |

## Current snapshot (re-check file; do not treat as eternal)

Pinned against upstream `master` shape (verify before citing defaults):

**`FishCVars` (`fish.*`)** — fields historically include EORG popup (`SERVER | REPLICATED`), CRT toggles (`CLIENTONLY | ARCHIVE`), achievement DB limits (`SERVERONLY`), aghost interaction flags (`SERVERONLY | ARCHIVE`), and `CasingDespawnSeconds` → `fish.casing_despawn_seconds` (`SERVERONLY`, default historically `60f`).

**`FishCCVars` (`pg.*`)** — empty shell `FishCCVars.cs` + `FishCCVars.PerformanceGuardian.cs` fields: `pg.enabled`, `pg.sample_interval_seconds`, incident thresholds, confirmations/warmup, nearby range, top-entity limit, `pg.diagnose_budget_ms`, and `pg.ui_refresh_seconds` (`REPLICATED | ARCHIVE` for the open admin window). Read defaults from the Create calls, not from this paragraph.

`SpentCasingSystem.MarkSpent` copies `FishCVars.CasingDespawnSeconds` once onto `SpentCasingComponent.DespawnSeconds` when the component is added. Later CVar edits do not retune casings that are already spent. A `0` value is clamped and then raised to a tiny `MinLifetimeSeconds` at arm time so despawn still happens next tick — confirm constants next to `TryArmDespawn`.

## Flag choice (why, not trivia)

- `SERVERONLY`: client never sees it. Casing despawn and achievement DB caps are server-only because the client does not run `MarkSpent` and does not write achievement progress rows.
- `REPLICATED`: client UI reads it (EORG popup time). Do not replicate a database cap.
- `CLIENTONLY | ARCHIVE`: CRT toggles stay in client config.
- `ARCHIVE` on aghost flags keeps admin choice in server config. Comments in `FishCVars.cs` explain localhost unrestrict defaults — reverse proxies often present `127.0.0.1`; local dev may flip via `development.toml`.

`HandcuffComponent.BreakoutTime` is a `[DataField]`, not a CVar. Do not add `fish.breakout_seconds` unless a designer asks for a live server-wide knob. Prototype overrides already vary (cable/zipties, abductor, cult, straitjacket, …) — list them from YAML when needed.

## Related skills


- `ss14-weapons-guns` — SetCartridgeSpent, eject, execution raise
- `ss14-bugfix-patterns` — merged casing / hand / cuff / IPC fix shapes
- `ss14-achievements` — prototypes, CVars, AchievementSystem
- `ss14-admin` — admin flags, aghost CVars
- `ss14-performance-guardian` — PgLoadClassifier, admin window, `pg.*` CVars
- `ss14-anti-hallucination` — known false claims agents must not invent

## Decision procedure when adding a CVar

1. Decide audience: server sim only, replicated UI, or client preference → pick flags.
2. Pick the class by prefix: gameplay `fish.*` → `FishCVars`; guardian diagnostics → `FishCCVars` / `pg.*`.
3. Grep the new config string across the tree before commit (`rg 'your.cvar.name'`).
4. If the value is copied onto a component at creation time, document that live edits do not retune old entities (casing pattern).
5. Prefer prototype DataFields for per-entity tuning (breakout times, blackout durations) unless ops need a live server-wide knob.
6. After edit, re-list Create calls in both CVar files so PR text does not invent defaults.

## Antipatterns

- Reading `FishCVars.CasingDespawnSeconds` on the client. Flag is `SERVERONLY`; `MarkSpent` returns unless `_net.IsServer`.
- Changing the CVar and expecting casings that already have `SpentCasingComponent` to pick up the new lifetime.
- Putting player-facing text in a CVar and skipping FTL. `EorgPopupMessage` is an admin string, not a prototype name.
- Naming guardian CVars `fish.pg_*` or stuffing them into `FishCVars`. Use `FishCCVars` / `pg.*`.
- Inventing a CVar name from memory in a PR body — paste from the `CVarDef.Create` call you opened.
