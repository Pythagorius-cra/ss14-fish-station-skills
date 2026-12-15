---
name: ss14-onboarding
description: "First five minutes after installing this Fish Station skill pack: copy skills, open the router, anti-hallucination, one sample bug path, Pythagorius PR shape, CodeRabbit Disagree/Resolving. Use right after install or when an agent does not know where to start."
type: workflow
lifecycle: active
---

# Onboarding (first five minutes)

You just copied this pack. Do **not** start coding yet. Walk the steps below once, then use the router for every real task.

**Why use this pack:** plan-only simulation (~91% with skills vs ~41% without). Charts and failure modes: `docs/simulation-proof/` in this repository (README there).

## Timeless rules

1. Install is **copy folders** — this pack does not replace `.agents/skills` inside `makura-games/fish-station`.
2. Always open **`ss14-skill-router`** by player symptom / problem class before guessing a system name.
3. Never invent CI names, APIs, or “merged” open PRs — read `ss14-anti-hallucination` first.
4. Fix shape: one player failure → one engine lie → one `Can*` / one partial / one event → tests that lock the contract (`ss14-pythagorius-workflow`).
5. Every CodeRabbit thread: commit link **or** explicit `Disagree — leaving as-is` + `Resolving`. Never silent resolve after a no-op.
6. Skills age by **invariants + re-verify paths**, not by memorized SHAs or CI nicknames. Before coding, confirm named symbols on game `master`.

## Minute-by-minute path

### 1) Copy skills

| Agent | Destination for each folder under `skills/` |
| --- | --- |
| Cursor | `.cursor/skills/` |
| Claude Code | `.claude/skills/` |
| Other | usually `.agents/skills/` |

Reload / restart the chat if the agent was already open. Confirm a folder like `ss14-skill-router` exists at the destination.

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

### 5) Pythagorius PR shape

When you will open a game-repo PR, read `ss14-pythagorius-workflow` (body sections **Коротко / Что было / Что сделал / Тесты**, one `Can*` gate, `_Fish` partials). CI / changelog / `master` branch: `ss14-pr-workflow`.

### 6) CodeRabbit Disagree / Resolving

Agree → reply with what changed + commit URL. Decline → exact shape:

```text
Disagree — leaving as-is.

This is a Trivial/nitpick style preference, not a correctness issue. <one sentence why the existing pattern is intentional>.

Resolving.
```

Say **Disagree** and **Resolving** in the thread text. Do not only click resolve in the UI. Full templates: `ss14-pythagorius-workflow`.

## How to re-verify (light)

Do this **before** treating any named fact as current. Prefer paths over memory.

| Claim class | Light check |
| --- | --- |
| Skill pack installed | Destination still has `ss14-skill-router/SKILL.md` |
| Type / system / CVar exists | Open path or `rg` on `makura-games/fish-station` `master` |
| CI workflow display name | `rg '^name:' .github/workflows/*.yml` (do not invent names) |
| Open draft still unmerged | `gh pr view 681 --repo makura-games/fish-station --json state,mergedAt` (and `683`) |
| Popup API for new code | `[Obsolete]` on `Content.Shared/Popups/SharedPopupSystem.cs` — use `PopupEntity` |
| Pack “why” numbers | Re-read `docs/simulation-proof/` — do not invent new percentages |

Maintainer refresh after fish-station merges: `ss14-skill-changelog`. Upstream SHA note: `docs/UPSTREAM-PIN.md`.

## Related skills

- `ss14-skill-router` — symptom → skill entry map (open after this file)
- `ss14-anti-hallucination` — known false claims agents must not invent
- `ss14-skill-evals` — self-check scenarios (must-say / must-not)
- `ss14-pythagorius-workflow` — PR body shape, Can* gates, CodeRabbit templates
- `ss14-pr-workflow` — master PRs, CI names, changelog, auto-draft label
- `ss14-skill-changelog` — refresh this pack after upstream merges
- `ss14-bugfix-patterns` — merged hand / casing / cuff / IPC fix shapes
- `ss14-interaction-system` — HandOfferSystem.CanHandOff (sample path)
