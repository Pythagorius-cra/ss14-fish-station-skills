---
name: ss14-onboarding
description: "First five minutes after installing this Fish Station skill pack: copy skills without overwriting fish-station engine bridges, open the router, anti-hallucination, one sample bug path, official PR template vs optional Pythagorius author style, CodeRabbit Disagree/Resolving. Use right after install or when an agent does not know where to start."
type: workflow
lifecycle: active
---

# Onboarding (first five minutes)

You just copied this pack. Do **not** start coding yet. Walk the steps below once, then use the router for every real task.

**Why use this pack:** `docs/simulation-proof/` is a **plan-only** exercise (no patches) scored by the author against a rubric. It is not measured patch or CI success. Read the methodology caveats in `docs/simulation-proof/MEGA-RESULTS.md` before citing any percentage from that write-up. Charts: `docs/simulation-proof/README.md`.

## Timeless rules

1. Install is **copy folders** into a user-level or separate-project skills dir. Inside a `makura-games/fish-station` clone, do **not** copy this pack over `.agents/skills` or `.cursor/skills` (engine bridges, ~42 skills, `check-skill-bridges.ps1`).
2. This pack is a **second source of truth** (gameplay / Fish process, e.g. `ss14-pvs-system`) alongside in-repo engine skills (e.g. `ss14-pvs`).
3. Always open **`ss14-skill-router`** by player symptom / problem class before guessing a system name.
4. Never invent CI names, APIs, or “merged” open PRs — read `ss14-anti-hallucination` first.
5. Example fix shape in this pack: one player failure → one engine lie → one `Can*` / one partial / one event → tests that lock the contract. PR **body** style is separate — see minute 5.
6. Every CodeRabbit thread: commit link **or** explicit `Disagree — leaving as-is` + `Resolving`. Never silent resolve after a no-op. Reply templates in `ss14-pythagorius-workflow` are that author’s style; the official changelog contract is `ss14-pr-workflow`.
7. Longevity is a **design goal** for a new pack: **invariants + re-verify paths**, not a proven year of durability and not memorized SHAs or CI nicknames. Before coding, confirm named symbols on game `master`.

## Minute-by-minute path

### 1) Copy skills (do not overwrite game bridges)

Prefer a **user-level** directory, or a **separate project** that is not a `makura-games/fish-station` clone:

| Agent | Destination for each folder under `skills/` |
| --- | --- |
| Cursor | `~/.cursor/skills/` or `.cursor/skills/` in a separate project |
| Claude Code | `~/.claude/skills/` or `.claude/skills/` in a separate project |
| Other | usually `~/.agents/skills/` or `.agents/skills/` in a separate project |

**Inside a fish-station clone, do not copy this pack** over `.agents/skills` or `.cursor/skills` (or the `.agent` / `.claude` / `.github` bridges). Those paths already hold game engine skills (~42). `check-skill-bridges.ps1` (`pwsh ./.agents/skills/check-skill-bridges.ps1` in the game repo) keeps the bridges aligned. Overwriting them removes the bridges.

This pack is a **second source of truth** for gameplay and Fish process (example: `ss14-pvs-system`). In-repo engine skills stay beside it (example: `ss14-pvs`). If you need both, use a user-level dir or a dedicated overlay path that does not replace the bridges.

Reload / restart the chat if the agent was already open. Confirm `ss14-skill-router/SKILL.md` exists at the destination you actually chose.

### 2) Open the router

Tell the agent: **open `ss14-skill-router`**.

Match a **problem class** row (hands transfer, spent ammo lifetime, draft vs shipped, …), open that skill, then follow its **Related skills**. Do not route by a one-off bug title alone.

### 3) Anti-hallucination gate

Open `ss14-anti-hallucination` before asserting:

- fake workflow names (`Ss14 Prediction Safety`, …)
- obsolete popups (`PopupClient` / `PopupPredicted` for new code)
- open drafts as shipped (`#681`, `#683`, …)
- wrong CVar class (`fish.pg_*` on `FishCVars`)

Decision procedure: prefer the skill invariant → re-verify the path on `master` → if unsure, say what you could not verify.

### 4) One sample bug path (hands)

Use this once so the Related chain is muscle memory:

| Step | Open | What to take away |
| --- | --- | --- |
| Symptom | Router → “Hand / Alt transfer of a proxy…” | Durable class, not the ticket title |
| Hub | `ss14-interaction-system` | `CanHandOff` is the gate |
| Detail | `ss14-virtual-items` + `ss14-bugfix-patterns` | `TryDrop` deletes virtual items; borg module hands ≠ always `Unremoveable` |
| Sanity | `ss14-anti-hallucination` | Do not invent a second transfer helper |

Then stop — you have practiced the loop. Real bugs go back to the router.

### 5) Official PR template; Pythagorius is optional author style

The official fish/sunrise pull request is a short description plus the player changelog — about «Краткое описание» and a `:cl:` block. That contract is `ss14-pr-workflow` and the game repo `CONTRIBUTING` / `.github/PULL_REQUEST_TEMPLATE.md`. Open `ss14-pr-workflow` for CI, changelog, and `master`.

`ss14-pythagorius-workflow` is **one contributor’s preferred** style (sections **Коротко / Что было / Что сделал / Тесты**, one `Can*` gate, `_Fish` partials, CodeRabbit reply shape). Use it only when the author or maintainer wants that style. It is not the only acceptable PR format, and it does not replace the official changelog.

### 6) CodeRabbit Disagree / Resolving

Agree → reply with what changed + commit URL. Decline → exact shape:

```text
Disagree — leaving as-is.

This is a Trivial/nitpick style preference, not a correctness issue. <one sentence why the existing pattern is intentional>.

Resolving.
```

Say **Disagree** and **Resolving** in the thread text. Do not only click resolve in the UI. That reply shape is the optional author style in `ss14-pythagorius-workflow`. The player changelog still follows `ss14-pr-workflow`.

## How to re-verify (light)

Do this **before** treating any named fact as current. Prefer paths over memory.

| Claim class | Light check |
| --- | --- |
| Skill pack installed | Destination still has `ss14-skill-router/SKILL.md` |
| Type / system / CVar exists | Open path or `rg` on `makura-games/fish-station` `master` |
| CI workflow display name | `rg '^name:' .github/workflows/*.yml` (do not invent names) |
| Open draft still unmerged | `gh pr view 681 --repo makura-games/fish-station --json state,mergedAt` (and `683`) |
| Popup API for new code | `[Obsolete]` on `Content.Shared/Popups/SharedPopupSystem.cs` — use `PopupEntity` |
| Pack “why” numbers | Re-read `docs/simulation-proof/MEGA-RESULTS.md` methodology caveats: plan-only, author-scored rubric, not patch/CI success. Do not invent new percentages |

Maintainer refresh after fish-station merges: `ss14-skill-changelog`. Upstream pins, including the RobustToolbox SHA: `docs/UPSTREAM-PIN.md`.

## Related skills

- `ss14-skill-router` — symptom → skill entry map (open after this file)
- `ss14-anti-hallucination` — known false claims agents must not invent
- `ss14-skill-evals` — self-check scenarios (must-say / must-not)
- `ss14-pr-workflow` — official short description, `:cl:` player changelog, CI, `master`
- `ss14-pythagorius-workflow` — optional author PR/CodeRabbit style; not the fish/sunrise template
- `ss14-skill-changelog` — refresh this pack after upstream merges
- `ss14-bugfix-patterns` — merged hand / casing / cuff / IPC fix shapes
- `ss14-interaction-system` — HandOfferSystem.CanHandOff (sample path)
