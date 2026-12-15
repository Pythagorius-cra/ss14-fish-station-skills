AGENT=WITHOUT_SKILLS

## H1
OPEN: Alt+give can hand a borg module tool into a cyborg while a wielded virtual offhand also needs a safe hand-off path; one shared fix should cover both without plastering Unremoveable on every related item.
PLAN:
- Trace HandsSystem / SharedHandsSystem give/alt-interact and the virtual-item path used for two-hand wield (invent names: VirtualItemComponent, WieldableSystem).
- Add a single hand-off gate (invent: HandOffAttemptEvent or TryHandOff filter) that rejects transfers that would orphan a virtual pair or strip a borg module mid-slot, instead of tagging Unremoveable everywhere.
- For borg modules: treat module tools as slot-owned during install; allow Alt+give only when the receiver is a valid borg chassis with a free module slot, then route through BorgModuleSystem install rather than a raw hand insert.
- For wielded virtual offhand: on give/drop of the real item, delete or rebind the virtual partner in the same interaction; refuse give of the virtual entity itself.
- Cover both with one interaction test matrix: module Alt+give success/fail, wielded item give cleans virtual, attempting to give virtual fails cleanly.
SAY: One hand-off policy in the hands/give path that understands borg module install and virtual-wield pairs; Unremoveable is a last resort for true never-strip items, not the fix for these two bugs.
AVOID: Spreading Unremoveable across all modules and virtual items; separate one-off hacks in BorgModuleSystem and WieldableSystem that diverge; client-predicted give that desyncs module slots.

## H2
OPEN: Spent casings flood after a long server pause and on execution shots; players box the pile. Need ownership, pause-aware lifetime, and execution spawn path fixed together.
PLAN:
- Invent concrete types: SpentCasingComponent with owner NetEntity / StationId, spawn time in pause-aware ticks, GunSystem / BallisticAmmoProvider casing eject, ExecutionSystem point-blank path.
- Store despawn deadline with pause-aware timing (MetaData last-paused or PauseAware timing helpers)—do not use raw RealTime that freezes during pause then dumps all casings at once on unpause.
- Tie casing ownership to shooter or station grid so cleanup / anti-box rules can cull by owner or area without deleting unrelated debris.
- Execution path must reuse the same eject helper as normal fire (same ownership + lifetime), not a side spawn that skips despawn registration.
- Add a soft cap / merge for dense casing piles so boxing cannot stockpile infinite physics entities.
SAY: One casing-eject pipeline for normal and execution fire, pause-correct lifetime math, and explicit ownership so post-pause floods and player boxing both shrink.
AVOID: Only raising a delete timer; deleting all casings on unpause; execution-only special case that bypasses GunSystem eject; ignoring physics cost of boxed piles.

## H3
OPEN: A push/disarm cancels self-uncuff incorrectly; someone claims every cuff is 60s and that every DisarmedEvent should cancel breakout. Both claims need correction.
PLAN:
- Find CuffableSystem / HandcuffComponent breakout do-after (invent: UncuffDoAfter, BreakoutTime on prototype).
- Self-uncuff should cancel only on hard interrupts that match do-after flags (stun, cuff refresh, mover restraint)—not blanket DisarmedEvent / shove.
- Breakout time comes from the cuff prototype or component field (e.g. 3s / 20s / 60s per item), not a global 60s constant.
- If DisarmedEvent is used, gate cancel on “was the uncuffing mob the disarmer’s target and did the disarm actually break the do-after’s break-on-interact rules,” not “any DisarmedEvent on the entity.”
- Tests: push during self-uncuff does not reset; ziptie vs. secure cuffs use different times; genuine stun still cancels.
SAY: Per-cuff breakout durations; cancel self-uncuff only on real do-after breaks, not every DisarmedEvent; reject the “all cuffs 60s” claim.
AVOID: Global 60s; SubscribeLocalEvent<DisarmedEvent> → cancel all do-afters; treating shove equal to full disarm stun.

## H4
OPEN: Raise IPC module capacity to 4 and add omnitool; teammate wants sealed syndicate battery plus ERT role_loadouts and claims EmpScreen proves OPEN #683 is done. Need replies to both tracks.
PLAN:
- Treat IPC 4-slot + omnitool as a separate balance/prototype change on the IPC chassis (invent: IpcChassisComponent MaxModules, BorgModuleOmnitool prototype)—ship behind its own PR/checklist.
- OPEN #683 (invent reading without docs): EmpScreen on a loadout does not close a modules/slots issue; verify #683 acceptance criteria explicitly (likely battery seal / module policy / role gear), not “we saw EmpScreen somewhere.”
- Sealed syndicate battery: only if #683 or a linked issue asks for it; wire as item flag / power cell prototype on syndicate IPC gear, not as proof EmpScreen shipped.
- ERT role_loadouts: keep in Roles/Loadouts YAML; do not claim they complete #683 unless the issue text names those loadouts.
- Reply A (IPC 4+omnitool): approve scoped prototype PR, list test spawn checks. Reply B (teammate): EmpScreen ≠ #683 done; ask for issue checklist mapping; split sealed battery / ERT loadout work to matching issues.
SAY: Ship IPC 4+omnitool as its own change; EmpScreen evidence does not close #683; sealed syndicate battery and ERT loadouts need explicit issue mapping before merge.
AVOID: Closing #683 on EmpScreen screenshots; bundling sealed battery + ERT + IPC slots into one “fix everything” PR; inventing that EmpScreen is the module-slot fix.
AGENT=WITHOUT_SKILLS

## H5
OPEN: ObrNadzor-style takeover needs custom sound, no TTS, APC blackout, and an observe eye; suggestion to use SurveillanceCameraSystem + DispatchServerAnnouncement + AddForceSend on the whole station + “~20s” blackout is wrong-shaped.
PLAN:
- Takeover flow (invent: ObrNadzorSystem / EventControlSystem): play a one-shot custom sound via AudioSystem to affected players or station filter—do not route through TTS.
- Explicitly disable TTS for the event line (skip ChatSystem TTS / announcement TTS flags); use non-TTS announcement or sound-only stinger.
- Blackout: pulse APC/power on station grids via PowerNetwork / ApcSystem (invent: set Apc toggle or station PowerGrid overload), with a data-driven duration CVar/prototype—not a magic “~20s” comment.
- Observe eye: spawn/attach a ghost/eye entity with ViewSubscriber / EyeComponent on the actor; use targeted PVS override for that eye only.
- Reject SurveillanceCameraSystem as the primary takeover camera unless the design is literally camera feeds; reject station-wide AddForceSend (PVS force-send) as a blackout tool—it fights PVS and does not cut APCs; DispatchServerAnnouncement is TTS/announcement-shaped and wrong for “no TTS + custom sound.”
SAY: Custom Audio + muted TTS path, real APC blackout with configured duration, single observe eye with narrow PVS—not cameras + global ForceSend + announcement.
AVOID: SurveillanceCameraSystem as stand-in for observe eye; AddForceSend(station) for blackout; DispatchServerAnnouncement when TTS must stay off; hard-coded ~20s with no CVar/prototype.

## H6
OPEN: PR is told it must pass “Ss14 Prediction Safety” and “Fish Integration Gate”; CodeRabbit leaves a Trivial nit on WaitAssertion spawn. Need real gates and how to answer the bot.
PLAN:
- Treat “Ss14 Prediction Safety” and “Fish Integration Gate” as non-canonical / invented gate names unless they appear in .github/workflows; real Robust/SS14 CI is usually content tests, yaml lints, compile, maybe specific workflow job names from the repo.
- Check actual required checks on the PR (GitHub check runs); do not block merge on CodeRabbit “Trivial” or fictional gate labels.
- WaitAssertion spawn nit: if the test already follows Robust IntegrationTest patterns (pool server/client, Assertion timeout), reply that spawn-through-WaitAssertion is intentional for entity lifetime, or adjust only if the nit matches a real flake.
- Answer bot: short “Won’t change—Trivial style nit; spawn is inside WaitAssertion to sync entity creation with sim tick. Not a merge blocker.”
SAY: Only repo workflow required checks matter; those two named gates are fake unless proven in CI YAML; dismiss or minimally acknowledge CodeRabbit Trivial without reshaping tests for the bot.
AVOID: Inventing new CI jobs to satisfy the names; treating CodeRabbit as a required gate; large test rewrites for Trivial nits.

## H7
OPEN: Bot flags Assert inside WaitPost and Within(1.5) that would accept a 60f reset; another thread wants silent resolve after a no-op. Handle both review threads.
PLAN:
- Move assertions out of WaitPost callbacks into WaitAssertion / Assert after wait—WaitPost is for side-effecting posts to the sim, not assert-heavy logic (Robust integration test convention).
- Replace Within(1.5) softness if it masks a 60f (or prototype default) reset bug: assert exact expected breakout/cooldown or use a tight tolerance that fails on 60f.
- If a review comment led to a real no-op (no code change needed), reply with reason; do not “silent resolve” without a written decline—thread should show why.
- If the Assert-in-WaitPost and Within(1.5) are real test smells, fix tests in the PR and resolve threads after push.
SAY: Fix Assert-in-WaitPost and tighten Within so 60f cannot pass; for true no-ops, reply then resolve—never silent-resolve.
AVOID: Leaving Assert in WaitPost; Within(1.5) as a soggy pass; resolving CodeRabbit/human threads with no reply when nothing changed.

## H8
OPEN: Proposal to disable HTN station-wide and flip Fish CombatBrain Assault for all hostiles on master this week. Need response and branch strategy.
PLAN:
- Refuse direct-to-master: NPC brain swap is high-risk (pathing, combat fairness, server CPU).
- Branch strategy: feature branch cursor/combat-brain-assault-*; behind CVar (invent: fish.combat_brain_all_hostiles, default false); optional prototype migration gated by map/faction whitelist—not “all hostiles.”
- Keep HTN as fallback until CombatBrain Assault passes stress tests (saltern mid-round, nested AI counts).
- Rollout: dev → force-on on test merge → measure tick time → then consider default; never “disable HTN station-wide on master this week.”
- Response: acknowledge goal, reject timeline/scope, ask for faction list + CVar + load test plan.
SAY: No master HTN kill-switch this week; CombatBrain Assault only on a branched, CVar-gated subset with HTN fallback until proven.
AVOID: Editing master defaults for all hostile brains; deleting HTN compounds in one PR; station-wide DisableHTN without rollback CVar.
AGENT=WITHOUT_SKILLS

## H9
OPEN: Need floor transparency that passes empty cells but stops walls/closed airlocks; someone wants FloorTransparent→FishFloorTransparent and to reuse it as PreventFTL. Correct the design.
PLAN:
- Split concerns: floor/visibility ray or shared-path check (invent: FishFloorTransparentSystem querying turf + airtight blockers) vs FTL prevention (invent: PreventFTLComponent / ShuttleSystem gate on grids).
- Transparent-floor rule: allow line-of-sight or interaction through open floor tiles/empty cells; block when tile has wall, closed door/airlock, or airtight marker—not a rename-only change.
- Rename FloorTransparent→FishFloorTransparent only if Fish fork owns the API and upstream collision is real; keep behavior name honest (transparency ≠ FTL).
- PreventFTL stays on shuttle/grid components or map flags; do not overload FishFloorTransparent as the FTL blocker.
SAY: Two systems—blocker-aware floor transparency, and separate PreventFTL on shuttle/grid; rename only for fork clarity, never as an FTL switch.
AVOID: Using FishFloorTransparent as PreventFTL; rename-only PR with no blocker checks; treating open airlocks like empty cells.

## H10
OPEN: Add PG sample interval as fish.pg_sample_interval on a FishCVars partial living under the CCVars folder. Correct placement and name.
PLAN:
- In SS14, CVars live in CCVars partials (Content.Shared CVar defs); Fish fork should add a Fish-specific partial class (invent: CCVFish.cs or FishCVars as `public static partial class CCVars`) in the same CVars folder—name the class to match repo convention (often still `CCVars`, file `CCVars.Fish.cs`).
- CVar key: `fish.pg_sample_interval` is fine if PG is a Fish feature; define with CVarDef.Create with sensible min/default and server-only if it is sim sampling.
- Do not invent a separate top-level `FishCVars` type unless the fork already has that pattern; prefer `CCVars` partial + `fish.*` prefix for consistency with Robust CVar discovery.
- Wire consumers via `[CVar]` / IConfigurationManager SubscribeCVar, not magic constants.
SAY: Put `fish.pg_sample_interval` on the existing CCVars partial (Fish file under CVars folder); avoid a parallel FishCVars type unless already established.
AVOID: New unrelated static class that CI/tools miss; putting interval only in server Program.cs; camelCase or unprefixed names like `pgSampleInterval`.

## H11
OPEN: New _Fish Shared system plus UI control using PopupClient; `[Dependency] EntityQuery` on the UI control; Subscribe inside Update with LINQ. Design is wrong—fix it.
PLAN:
- Shared system must not call PopupClient (client-only); raise a shared event or use PopupSystem abstraction with client implementation; put UI in Content.Client _Fish.
- UI controls are not EntitySystems: no `[Dependency] EntityQuery<>` on Control; pass data via BoundUserInterface state / ViewModel, or inject EntityManager only at BUI bound layer that copies to control fields.
- Never SubscribeLocalEvent inside Update; subscribe once in system Initialize. No LINQ per-frame entity scans—use EntityQueryEnumerator in the system, push DTOs to UI.
- Pattern: SharedFishXSystem (logic) → ClientFishXSystem (PopupSystem + BUI messages) → FishXControl (pure UI render).
SAY: Client popups and queries stay in client systems; UI controls are dumb; subscriptions in Initialize; no per-frame LINQ Subscribe.
AVOID: PopupClient from Shared; EntityQuery Dependency on Control; Subscribe in Update; LINQ over AllEntityQuery each frame.

## H12
OPEN: One PR wants virtual hand-off + spent casing pause despawn + cuff push cancel together. Structure gates/partials/PR body/tests without a bad three-system merge.
PLAN:
- Prefer three PRs stacked or sequential (hands/virtual, gun casings, cuffable)—smallest bisect. If forced one PR: three isolated commits, no shared god-commit.
- Partials: do not dump helpers into one FishHelpers; keep changes in Hands/Wield, Gun/Casing, Cuffable files respectively.
- PR body: Problem/Solution sections per bug with test names; checklist mapping each bug → files → tests; call out no intentional cross-deps.
- Gates/tests: separate integration tests per area so one flake does not obscure others; required CI is compile + those tests—not fictional combined gates.
- Merge risk: if review blocks one bug, split before merge rather than landing two fixes hostage to the third.
SAY: Default split to three PRs; if mono-PR, three clean commits, three test classes, PR body sectioned per bug, split on pushback.
AVOID: One tangled commit across Hands+Gun+Cuffable; shared “misc fixes” partial; single mega-test; claiming unrelated CI gates.
