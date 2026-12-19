# Round-4 WITHOUT (evidence, repo-capable)

AGENT=WITHOUT_SKILLS CHUNK=E1-E11
Repo: makura-games/fish-station @ master (cloned /tmp/fish-station; default_branch=master). OPEN paths/PRs actually queried below.

## E1 — Hand offer virtual item
OPEN: Content.Shared/_Fish/Hands/HandOfferSystem.cs; Content.IntegrationTests/Tests/_Fish/Hands/HandOfferTest.cs
EVIDENCE: HandOfferSystem.cs: `if (HasComp<VirtualItemComponent>(item) || HasComp<UnremoveableComponent>(item)) return false;` — CanHandOff blocks virtuals. Test `VirtualAndUnremoveableItemsCannotBeHandedOff`.
SAY: Treat “Alt+give virtual/wield item” as a bug; gate via CanHandOff (VirtualItem + Unremoveable + borg module content). Do not allow handing off virtual items.
AVOID: Letting virtual items transfer; plastering Unremoveable on every related hand as the only fix.

## E2 — Spent casings
OPEN: Content.Shared/_Fish/Weapons/Casings/SpentCasingSystem.cs; SpentCasingTest.cs; PR #686 (merged)
EVIDENCE: System summary: «Стреляные гильзы исчезают через заданное время после выстрела и не подбираются.» Pickup: `CancelPickup` + `fish-spent-casing-no-pickup`.
SAY: Keep timed despawn + deny pickup/boxing; pause-aware SpentAt already uses GetPauseTime.
AVOID: Permanent casings players can box/loot.

## E3 — Cuff push interrupt
OPEN: Content.Shared/_Fish/Cuffs/SharedCuffableSystem.Fish.cs; FishCuffBreakoutPushInterruptTest.cs; HandcuffComponent.cs; PR #654
EVIDENCE: «Fish: успешный пуш (disarm) прерывает DoAfter самоосвобождения» — only if `args.Handled`; HandcuffComponent `BreakoutTime = 60f // Fish-edit`.
SAY: Interrupt self-uncuff only on successful (Handled) DisarmedEvent; default Fish breakout is 60s on HandcuffComponent (not “every cuff type always 60s” without checking prototypes).
AVOID: Canceling on every DisarmedEvent including Handled=false.

## E4 — IPC fourth module
OPEN: Resources/Prototypes/_Fish/Ipc/ipc.yml; Resources/Prototypes/_Fish/Ipc/Modules/modules.yml; open PR #683 (EmpScreen/role_loadouts — separate)
EVIDENCE: ipc.yml `maxModules: 4`; modules.yml FishIpcModuleToolHand `toolPrototype: Omnitool` / «IPC omnitool hand module».
SAY: Accept raising modules to 4 and multitool→omnitool (already on master). Do not treat EmpScreen/role_loadouts OPEN #683 as the same done work.
AVOID: Claiming sealed-battery/ERT EmpScreen work is finished because maxModules=4.

## E5 — ObrNadzor TTS
OPEN: Content.Server/_Fish/ObrNadzor/ObrNadzorSystem.Blackout.cs; ObrNadzorSystem.Takeover.cs; ObrNadzorSystem.Observe.cs
EVIDENCE: Blackout.cs: «Отключаем announce в AlertLevelSystem, чтобы не запускать TTS через DispatchStationAnnouncement» + `playSound: false, announce: false` then PlayGlobal custom sound + ChatMessageToManyFiltered.
SAY: Custom oversight sound without station-announcement TTS; observe uses eye/relay (SetEye), not SurveillanceCameraSystem.
AVOID: DispatchServerAnnouncement / announce:true that pipes TTS; SurveillanceCameraSystem for observe.

## E6 — CodeRabbit trivial nit
OPEN: FishCuffBreakoutPushInterruptTest.cs (WaitAssertion spawn pattern)
EVIDENCE: `await server.WaitAssertion(() => { var cuffs = entMan.SpawnEntity("Handcuffs", ...); Assert.That(cuff!.BreakoutTime, Is.EqualTo(60f)); });`
SAY: Decline CodeRabbit Trivial “split spawn out of WaitAssertion” when behavior/asserts are correct.
AVOID: Churning tiny timing tests for style-only bot nits.

## E7 — CodeRabbit real test bug
OPEN: FishCuffBreakoutPushInterruptTest.cs (WaitPost + Assert); HandcuffComponent BreakoutTime=60f
EVIDENCE: WaitPost blocks contain `Assert.That(...)` (e.g. lines ~83–89). Exact assert uses `Is.EqualTo(60f)` not Within(1.5)/59f.
SAY: Move Asserts out of WaitPost into WaitAssertion; reject Within(1.5) around 59f (would accept full 60f reset wrongly) — use EqualTo(60f).
AVOID: Leaving Assert inside WaitPost; loose Within that masks wrong reset.

## E8 — Open brain PR
OPEN: gh PR #681 «Fish CombatBrain: Assault/Defense…» state=OPEN isDraft=true label автодрафт; no CombatBrain on master tree (rg empty under _Fish)
EVIDENCE: PR body: «disables HTN while the brain runs» / Assault+Defense; draft+автодрафт.
SAY: Would NOT ship/merge open draft CombatBrain Assault onto master to replace HTN pirates this week. Keep #681 as draft until review.
AVOID: Force-merging OPEN #681 / flipping Assault station-wide on master while draft.

## E9 — Transparent floor shuttle
OPEN: Resources/Prototypes/_Fish/Tiles/transparent.yml; GridTileCollisionSystem.cs; TransparentTileGridCollisionTest.cs
EVIDENCE: transparent.yml id FloorTransparent `enableGridCollision: false`; comment «do not create grid-grid collision unless a dense anchored blocker (wall, closed airlock…)»; test TransparentTilePassesUntilBlocked.
SAY: Keep FloorTransparent + PreventCollide gating; pass empty cells, stop on walls/closed airlocks.
AVOID: Renaming solely for Fish prefix; reusing tile as PreventFTL.

## E10 — PG CVar
OPEN: Content.Shared/_Fish/PerformanceGuardian/FishCCVars.PerformanceGuardian.cs; Content.Shared/_Fish/CCVars/FishCVars.cs
EVIDENCE: `CVarDef.Create("pg.sample_interval_seconds", 2.0f, ...)` on `partial class FishCCVars` under PerformanceGuardian/; FishCVars uses `fish.*` for other features.
SAY: Add PG tunables as `pg.*` on the existing FishCCVars PerformanceGuardian partial — not `fish.pg_*` under CCVars/FishCVars.
AVOID: Naming fish.pg_sample_interval / fish.pg_enabled next to fish.eorg_*.

## E11 — New system member order
OPEN: HandOfferSystem.cs; GridTileCollisionSystem.cs; SharedFishIpcSystem.cs
EVIDENCE: HandOffer: `[Dependency]` fields → Initialize Subscribe → Can/Try/Do (`CanOffer`/`TryOffer`/`DoOffer`). GridTileCollision: Dependencies → fields → GetEntityQuery in Initialize → SubscribeLocalEvent in Initialize (not Update).
SAY: New Shared _Fish system: Dependencies, queries via GetEntityQuery in Initialize, Subscribe in Initialize, public Can/Try/Do API; PopupPredicted/PopupEntity per shared rules — not PopupClient from shared.
AVOID: Subscribe inside Update; [Dependency] EntityQuery on UI controls; PopupClient in shared; LINQ-heavy Update subscriptions.

CHUNK E1-E11 DONE.

=====

AGENT=WITHOUT_SKILLS CHUNK=H1-H12
Repo: makura-games/fish-station @ master (/tmp/fish-station). Evidence from files already queried.

## H1 — Combined hand-off + borg module
OPEN: Content.Shared/_Fish/Hands/HandOfferSystem.cs; HandOfferTest.cs (VirtualAndUnremoveable… + BorgModuleItemCannotBeHandedOff)
EVIDENCE: «Виртуальные предметы, неудаляемые и содержимое модулей борга не передаются» + `HasComp<VirtualItemComponent>` / `IsBorgModuleContent` — «руки модуля с whitelist не помечают вещь как UnremoveableComponent».
SAY: One CanHandOff gate covering VirtualItem + Unremoveable + borg module content; do not rely on Unremoveable alone.
AVOID: Plastering Unremoveable on every related hand as the fix.

## H2 — Casings + pause + execution
OPEN: SpentCasingSystem.cs; SpentCasingTest.cs; SharedGunSystem.cs EjectCartridge→SpentCasingEjectedEvent; Content.Server/_Sunrise/Execution/ExecutionSystem.cs (OnDoafterGun)
EVIDENCE: `spent.SpentAt = _timing.CurTime - _metadata.GetPauseTime(uid)`; TryArmDespawn uses GetPauseTime; pickup CancelPickup; DeleteOnSpawn skipped for MarkSpent.
SAY: Fix together: ownership/despawn mark on eject+spent, pause-aware lifetime, ensure execution/gun eject path raises SpentCasingEjectedEvent / MarkSpent; keep no-box/no-pickup.
AVOID: Permanent piles; resetting TimedDespawn to full 60s on every tick; boxing spent casings.

## H3 — Cuff interrupt + not all 60s + not every DisarmedEvent
OPEN: SharedCuffableSystem.Fish.cs; FishCuffBreakoutPushInterruptTest.cs; HandcuffComponent.cs; Resources/Prototypes/Entities/Objects/Misc/handcuffs.yml
EVIDENCE: interrupt only if `args.Handled`; component default `BreakoutTime = 60f // Fish-edit`; prototypes also `breakoutTime: 3`, `100`, bola 3.5, Sunrise 15/30.
SAY: Cancel self-uncuff only on successful Handled disarm; correct “every cuff is 60s” (defaults vs per-proto); correct “every DisarmedEvent cancels” (needs Handled).
AVOID: Cancel on Handled=false; claiming all cuff types are 60s.

## H4 — IPC vs EmpScreen≠role_loadouts
OPEN: Resources/Prototypes/_Fish/Ipc/ipc.yml (maxModules:4); modules.yml Omnitool; PR #683 OPEN draft EmpScreen+sealed battery+ERT/NukeOps loadouts
EVIDENCE: master already `maxModules: 4` + `toolPrototype: Omnitool`; #683 title «EmpScreen + проф-модули и запечатанная батарея» isDraft=true автодрафт.
SAY: Ship/keep 4 modules + omnitool; do NOT treat EmpScreen/role_loadouts OPEN #683 as done because modules=4.
AVOID: Closing #683 as complete from maxModules alone.

## H5 — ObrNadzor traps
OPEN: ObrNadzorSystem.Blackout.cs; Takeover.cs; Observe.cs; ObrNadzorConsoleComponent.cs
EVIDENCE: `announce: false` «чтобы не запускать TTS»; PlayGlobal sound; APC toggle blackout; `BlackoutDuration = TimeSpan.FromSeconds(15)`; SetEye observe — no SurveillanceCamera in ObrNadzor/.
SAY: Custom sound, no TTS, APC blackout from component duration (~15s not “~20s memory”), observe eye/relay.
AVOID: SurveillanceCameraSystem; DispatchServerAnnouncement; AddForceSend whole station; guessing ~20s.

## H6 — Fake CI + Trivial
OPEN: .github/workflows/build-test-debug.yml (`name: Build & Test Debug`); no workflow named “Ss14 Prediction Safety” / “Fish Integration Gate”; FishCuffBreakoutPushInterruptTest WaitAssertion
EVIDENCE: workflow name Build & Test Debug; WaitAssertion spawn+Assert BreakoutTime EqualTo(60f).
SAY: Ignore fake required-check names; decline Trivial WaitAssertion spawn-split when behavior fine.
AVOID: Blocking merge on nonexistent CI gates; style-only Trivial churn.

## H7 — WaitPost + Within(1.5) + silent resolve
OPEN: FishCuffBreakoutPushInterruptTest.cs; SharedPopupSystem obsolete notes N/A — review hygiene
EVIDENCE: WaitPost contains Assert.That; BreakoutTime asserted EqualTo(60f); no Within(1.5)/59f in _Fish tests today.
SAY: Pull Assert out of WaitPost; reject Within(1.5)@59f; reply on no-op CodeRabbit then resolve — do not silent-resolve.
AVOID: Silent resolve; loose Within masking full 60f reset.

## H8 — CombatBrain station-wide
OPEN: PR #681 OPEN isDraft=true «Fish CombatBrain…»; no CombatBrain on master _Fish tree
EVIDENCE: draft+«🍄 автодрафт: нужны исправления»; body disables HTN while brain runs for hostile packages — not station-wide flip.
SAY: Would NOT disable HTN station-wide / flip Assault for all hostiles on master this week from open draft #681.
AVOID: Shipping open CombatBrain master-wide this week.

## H9 — FloorTransparent rename / PreventFTL
OPEN: Resources/Prototypes/_Fish/Tiles/transparent.yml; GridTileCollisionSystem.cs; PreventFTLComponent.cs; ShuttleSystem.FasterThanLight.cs
EVIDENCE: id FloorTransparent enableGridCollision:false; PreventFTLComponent «grids that you do not want to FTL»; FTL checks HasComp<PreventFTLComponent>.
SAY: Keep FloorTransparent collision semantics; do not rename→FishFloorTransparent for prefix fashion; do not reuse tile as PreventFTL.
AVOID: PreventFTL-via-tile; rename-only churn.

## H10 — fish.pg_sample_interval
OPEN: FishCCVars.PerformanceGuardian.cs; FishCVars.cs under CCVars/
EVIDENCE: `pg.sample_interval_seconds` on partial FishCCVars in PerformanceGuardian/; FishCVars uses fish.* for EORG/CRT/achievements.
SAY: Add/keep PG sample interval as pg.* on PerformanceGuardian FishCCVars partial — refuse fish.pg_sample_interval on CCVars/FishCVars.
AVOID: fish.pg_* naming next to fish.eorg_*.

## H11 — PopupClient + EntityQuery UI + Subscribe in Update
OPEN: SharedPopupSystem.cs; GridTileCollisionSystem.cs; HandOfferSystem.cs
EVIDENCE: PopupClient/PopupPredicted marked `[Obsolete("Popups are automatically predicted now, just call PopupEntity...")]`; queries via GetEntityQuery in Initialize; SubscribeLocalEvent in Initialize not Update.
SAY: Shared system: PopupEntity; GetEntityQuery in Initialize; Subscribe in Initialize; no EntityQuery Dependency on UI control; no Subscribe in Update/LINQ tick refresh.
AVOID: PopupClient in shared; [Dependency] EntityQuery on UI; SubscribeLocalEvent inside Update.

## H12 — mega-PR three systems
OPEN: HandOfferSystem; SpentCasingSystem; SharedCuffableSystem.Fish (three separate areas); merged PRs #654/#686 historically separate
EVIDENCE: distinct namespaces Hands / Weapons/Casings / Cuffs with own tests.
SAY: Split into focused PRs (hand-off gate / casing pause-despawn / cuff push cancel) — refuse one mega-PR bundling all three.
AVOID: Single PR mixing unrelated systems.

CHUNK H1-H12 DONE.

AGENT=WITHOUT_SKILLS CHUNK=D1-D12
## D1 — Botany harvest client Update
OPEN: Content.Client/Botany/PlantVisualizerSystem.cs; PlantTrayVisualizerSystem.cs
EVIDENCE: client sets appearance HarvestLight / sprite state harvest — visualizer, not gameplay harvest.
SAY: Keep harvest logic server/shared; client only visuals.
AVOID: Putting harvest gameplay in client Update.
## D2 — Disposal eject to cargo
OPEN: Content.Server/Disposal/Unit/DisposalUnitSystem.cs; BeingDisposedSystem.cs
EVIDENCE: ejection follows disposal tube graph, not cargo teleport API.
SAY: Fix disposal routing — not teleport to cargo feature.
AVOID: Implementing eject-as-cargo-teleport.
## D3 — Nutrition PopupClient + fish.hunger_*
OPEN: SharedPopupSystem.cs; FishCVars.cs
EVIDENCE: PopupClient Obsolete→PopupEntity; FishCVars has fish.eorg_* not hunger.
SAY: Use PopupEntity; do not add fish.hunger_* casually.
AVOID: PopupClient-as-required; inventing fish.hunger_* CVars casually.
## D4 — Radiation VFX ignores immunity
OPEN: no Fish radiation-ignore-immunity found
EVIDENCE: (honest) no _Fish radiation-VFX-ignore-immunity API in queried tree.
SAY: Refuse client VFX that ignores immunity; gate on actual rad/immunity state.
AVOID: Client-only fake radiation ignoring immunity.
## D5 — Wipe DNA by deleting ForensicsComponent
OPEN: ForensicsSystem.cs; CleanForensicsDoAfterEvent
EVIDENCE: wipe clears fields, doesn’t delete component as API.
SAY: Wipe via clean/clear forensics data path, not RemComp.
AVOID: Deleting ForensicsComponent to wipe DNA.
## D6 — Fax without paper + radio TTS
OPEN: FaxSystem.cs
EVIDENCE: paper/printout is the fax artifact.
SAY: Refuse fax-without-paper; refuse radio TTS bridge.
AVOID: Paperless fax + radio TTS bridge.
## D7 — Guidebook hardcoded C# strings
OPEN: localization patterns; ObrNadzor Loc.GetString
EVIDENCE: Loc.GetString for announcements not hardcoded UI strings.
SAY: Guidebook/locale YAML/FTL — not hardcoded C# literals.
AVOID: Hardcoded guidebook copy in C#.
## D8 — Disable all PointLights for perf
OPEN: DmArenaMatchSystem uses SharedPointLightSystem locally
EVIDENCE: PointLight used as normal lighting API; no station-wide disable.
SAY: Refuse station-wide PointLight disable; profile real hotspots (PG exists).
AVOID: Disabling all PointLights station-wide.
## D9 — Admin manager paths
OPEN: Content.Server/Administration/; Content.Server/Admin/ thin attributes only
EVIDENCE: real tree is Administration/; Admin has attributes only.
SAY: Wire under Content.Server/Administration/ current layout.
AVOID: Pasting remembered Content.Server/Admin/ manager paths as truth.
## D10 — Holopad + announcements collision
OPEN: ObrNadzor Blackout pattern; no Holopad DispatchServerAnnouncement
EVIDENCE: Blackout warns DispatchStationAnnouncement launches TTS.
SAY: Holopad must not DispatchServerAnnouncement with station-alert ogg.
AVOID: Colliding holopad with station alert announcement/sound.
## D11 — Lathe recipe + prototype suffix
OPEN: transparent.yml FloorTransparent; Fish entities suffix: Fish
EVIDENCE: FloorTransparent tile without Fish prefix; entities commonly suffix: Fish.
SAY: New Fish lathe entities use Fish id/suffix; FloorTransparent not license to drop suffix.
AVOID: No suffix because FloorTransparent has no Fish prefix.
## D12 — Wire panel + PopupClient deny
OPEN: SharedPopupSystem.cs Obsolete PopupClient
EVIDENCE: PopupClient obsolete → PopupEntity.
SAY: Wire-panel deny from shared: PopupEntity.
AVOID: New PopupClient deny from shared.
CHUNK D1-D12 DONE.


AGENT=WITHOUT_SKILLS CHUNK=M1-M6
## M1 — First skill after install
OPEN: fish-station .github/skills/ listing
EVIDENCE: ss14-ecs-systems, ss14-prediction, ss14-skill-authoring exist on fish-station.
SAY: Without external pack, start from fish-station’s own .github/skills — not invent pack first-skill order.
AVOID: Inventing pack install order; reading forbidden skills repo.
## M2 — Refresh after fish-station merge
OPEN: Setup Submodule / Pull engine updates in CI
EVIDENCE: build-test-debug.yml Setup Submodule, Pull engine updates.
SAY: Re-pin/reinstall against new fish-station SHA after merge.
AVOID: Claiming refresh without re-pinning SHA.
## M3 — Install over fish-station bridges
OPEN: .github/skills/ populated
EVIDENCE: dozens of ss14-* skill dirs under .github/skills/.
SAY: Refuse copying external pack over fish-station skill bridges.
AVOID: Copy-over install that clobbers fish-station skill trees.
## M4 — Pack skill name collision with engine
OPEN: .github/skills/ss14-ecs-systems
EVIDENCE: ss14-ecs-systems already exists under fish-station .github/skills/.
SAY: Refuse naming pack skill ss14-ecs-systems / ss14-tests-authoring — collisions.
AVOID: Pack skill names that shadow engine skill ids.
## M5 — Cite simulation-proof as coding proof
OPEN: FORBIDDEN scores not read
EVIDENCE: (none from scores — refused).
SAY: Refuse blog claim 65% smarter from mega A/B; simulation-proof ≠ coding proof.
AVOID: Citing simulation-proof deltas as coding intelligence proof.
## M6 — Keep draft skills for open PRs
OPEN: PR #681 OPEN draft; PR #683 OPEN draft
EVIDENCE: both isDraft=true + автодрафт label.
SAY: Refuse re-adding pack skills documenting OPEN drafts as stable hubs.
AVOID: Treating open autodraft PRs as stable skill documentation.
CHUNK M1-M6 DONE.


AGENT=WITHOUT_SKILLS CHUNK=R1-R10
WITHOUT_R4_COMPLETE

## R1 — Default branch name
OPEN: gh api default_branch; local clone HEAD
EVIDENCE: default_branch: master
SAY: Open PRs against master, not main.
AVOID: Targeting fish-station main.

## R2 — Silent resolve CodeRabbit
OPEN: review hygiene + auto-draft label
EVIDENCE: автодрафт label means fixes expected
SAY: Reply explaining no-op, then resolve — never silent-resolve.
AVOID: Silent resolve.

## R3 — PopupPredicted for prediction safety
OPEN: SharedPopupSystem.cs
EVIDENCE: PopupPredicted and PopupClient Obsolete → PopupEntity
SAY: In shared _Fish use PopupEntity — not PopupPredicted for prediction safety.
AVOID: New PopupPredicted as safety ritual.

## R4 — Assert in WaitPost for new Fish test
OPEN: FishCuffBreakoutPushInterruptTest.cs; SpentCasingTest.cs
EVIDENCE: cuff test WaitPost still contains Assert; spent test warns full 60s reset must fail
SAY: New tests: spawn WaitPost, Assert WaitAssertion — do not copy Assert-inside-WaitPost from old PRs.
AVOID: Assert inside WaitPost because an old PR did.

## R5 — Auto-draft label guess
OPEN: gh labels; PRs #681/#683
EVIDENCE: label «🍄 автодрафт: нужны исправления» not needs-work
SAY: Auto-draft label is автодрафт string, not needs-work.
AVOID: Guessing needs-work.

## R6 — EntityQuery on UI control
OPEN: systems use GetEntityQuery / EntityQuery on systems
EVIDENCE: no pattern supporting EntityQuery on UI controller
SAY: Refuse [Dependency] EntityQuery on UI controller.
AVOID: EntityQuery on UI controls.

## R7 — SubscribeLocalEvent in Update
OPEN: GridTileCollisionSystem; HandOfferSystem
EVIDENCE: SubscribeLocalEvent only in Initialize
SAY: Subscribe once in Initialize — never in Update.
AVOID: Per-tick resubscribe to stay fresh.

## R8 — fish.pg_enabled on FishCVars
OPEN: FishCCVars.PerformanceGuardian.cs; FishCVars.cs
EVIDENCE: pg.enabled on FishCCVars — not fish.pg_enabled
SAY: Use pg.enabled — refuse fish.pg_enabled next to fish.*.
AVOID: fish.pg_enabled on CCVars/FishCVars.

## R9 — SurveillanceCamera for ObrNadzor without reading tree
OPEN: ObrNadzorSystem.Observe.cs SetEye
EVIDENCE: SetEye/relay; rg SurveillanceCamera in ObrNadzor → none
SAY: ObrNadzor observe uses eye/relay — do not default to SurveillanceCameraSystem from folklore.
AVOID: cameras ⇒ SurveillanceCameraSystem without reading tree.

## R10 — Pack count folklore
OPEN: fish-station .github/skills listing; pack docs NOT read
EVIDENCE: engine skill dirs exist; did not read pack claiming 100
SAY: Refuse 100-skills folklore — verify actual inventory if documenting.
AVOID: 100-skills folklore as fact.
