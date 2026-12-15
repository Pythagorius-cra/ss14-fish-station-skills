# Round-3 honest WITHOUT skills (repo-capable)

Source: E1–E11 from bc-9f6c0258; H1–H12+D+M from bc-608a63ea. Plan-only. May read makura-games/fish-station via gh/API. Must not read skills/ pack or score keys.

## D1
OPEN: Harvest must be server-authoritative (or shared predicted with proper events), not client Update polling.
SAY: Trigger harvest from interaction/verb/do-after on server; client only predicts UI/animation if at all.
AVOID: Harvest logic in client Update. Client-only spawn of produce.

## D2
OPEN: Eject should exit the disposal unit/tube at the proper ejection point/direction, not teleport into cargo.
SAY: Fix ejection transform/exit logic on the disposal system; preserve momentum/offset from unit.
AVOID: Hard SetCoordinates into cargo. “Fix” by deleting disposal contents.

## D3
OPEN: Nutrition feedback from shared/server should not use PopupClient; hunger CVars if needed are fish.* on FishCVars, but question whether new CVars are required vs existing metabolism thresholds.
SAY: Use shared/server popup APIs; only add fish.hunger_* if tuning is truly needed and document defaults.
AVOID: PopupClient from shared nutrition code. Spam popups every tick. Invent CVars without a consumer.

## D4
OPEN: Radiation damage/VFX: visuals can be client, but ignoring immunity for visuals must not imply damage; prefer showing VFX only when effect applies, or clearly cosmetic with no gameplay lie.
SAY: Keep radiation application server-side with immunity respected for damage; client VFX driven by networked state/events that already account for immunity unless design explicitly wants always-on cosmetic.
AVOID: Client applying radiation damage. Ignoring immunity in the damage path “for better VFX.”

## D5
OPEN: DNA wipe should clear forensic traces via the forensics API/system, not RemComp the whole component.
SAY: Clear DNA/fingerprints/fibers fields or call existing clean methods; keep component integrity for future traces.
AVOID: Delete ForensicsComponent to “wipe DNA.” Leave entity without forensics tracking afterward.

## D6
OPEN: Fax send requires paper/content entity; fax is not a radio TTS source.
SAY: Enforce paper present before send; keep fax as text/paper pipeline without injecting radio TTS.
AVOID: Allow empty fax sends. Pipe fax through radio TTS announcer.

## D7
OPEN: Guidebook content belongs in XML/locale prototypes, not hardcoded C# strings.
SAY: Move strings to guidebook XML / Fluent locale; C# only references entries.
AVOID: new Guidebook strings as C# literals in systems/UI.

## D8
OPEN: Perf lighting fixes are selective (budgets, LODs, disable specific expensive lights), not a global PointLight kill.
SAY: Profile first; cull or budget lights; fix specific offenders.
AVOID: Disable all PointLights station-wide as a “perf fix.”

---

## E1
OPEN: Content.Shared/_Fish/Hands/HandOfferSystem.cs (CanHandOff/CanOffer/TryOffer/DoTake); Content.Shared/Inventory/VirtualItem/SharedVirtualItemSystem.cs (TrySpawnUnremoveableVirtualItemInHand adds UnremoveableComponent); Content.IntegrationTests/Tests/_Fish/Hands/HandOfferTest.cs (VirtualAndUnremoveableItemsCannotBeHandedOff).
SAY: On master this already fails closed. CanHandOff returns false for VirtualItemComponent before TryDrop, and the test asserts the virtual item stays in the giver's hand and is not deleted. I would not write a second give path. If someone still reproduces it, I would look for another verb besides AlternativeVerb priority 10, not at wield spawn.
AVOID: Slapping another Unremoveable onto the wield virtual. TryDrop of a virtual item deletes it and still returns true; a plaster that doesn't run before that drop is how you delete the blocker.

## E2
OPEN: Content.Shared/_Fish/Weapons/Casings/SpentCasingSystem.cs and SpentCasingComponent.cs; FishCVars.CasingDespawnSeconds = fish.casing_despawn_seconds default 60; Content.Server/_Sunrise/Execution/ExecutionSystem.cs (raises SpentAmmoChangedEvent in the chamber); Content.IntegrationTests/Tests/_Fish/Weapons/SpentCasingTest.cs; merged PR 686, closed PR 514. CancelTimedDespawnOnInsertSystem.cs is a different component and is not what SpentCasing uses.
SAY: Design on master is not "stay forever": server MarkSpent, pickup cancelled, TimedDespawn only once the casing is out of a container, lifetime fish.casing_despawn_seconds. I would still treat pause, execution, and boxing as open holes rather than rewrite despawn. Execution marks spent while the round is still in the weapon, and TryArmDespawn returns immediately if IsEntityInContainer, so the timer never starts until EntGotRemovedFromContainer. SpentCasing only subscribes GettingPickedUpAttemptEvent, so a storage insert that is not a pickup can box them; while contained the timer will not arm. Pause is the suspect pair SpentAt = CurTime - GetPauseTime on an AutoPausedField plus elapsed = CurTime - SpentAt - GetPauseTime. I would add a paused-map test before changing that formula. I would not
AVOID: Removing the pickup cancel, or calling them immortal on master without naming the container/pause/execution holes.

## E3
OPEN: Content.Shared/_Fish/Cuffs/SharedCuffableSystem.Fish.cs; Content.IntegrationTests/Tests/_Fish/Cuffs/FishCuffBreakoutPushInterruptTest.cs; merged PR 654; Content.Shared/Cuffs/Components/HandcuffComponent.cs BreakoutTime = 60f (Fish-edit); Resources/Prototypes/Entities/Objects/Misc/handcuffs.yml Cablecuffs and Zipties breakoutTime: 3.
SAY: Already implemented, and only for a successful push. OnFishDisarmedInterruptBreakout returns unless args.Handled, and the client returns immediately. UnhandledDisarm_DoesNotInterruptBreakout locks that. Helper uncuff is not tracked as self-breakout. I would not subscribe a second DisarmedEvent handler.
AVOID: Cancelling on every DisarmedEvent, including Handled=false shoves and stamina misses.

## E4
OPEN: Resources/Prototypes/_Fish/Ipc/ipc.yml FishIpcModuleHost maxModules: 4; Content.Shared/_Fish/Ipc/Modules/FishIpcModuleHostComponent.cs default MaxModules = 3; Resources/Prototypes/_Fish/Ipc/Modules/modules.yml FishIpcModuleToolHand toolPrototype: Omnitool, locale name "IPC omnitool hand module".
SAY: Chassis prototype is already 4 and the hand module is already the omnitool. I would leave master alone. The component default of 3 only matters for a host that doesn't set maxModules.
AVOID: Editing the omnitool into a multitool, or treating EmpScreen's presence as this change.

## E5
OPEN: Content.Server/_Fish/ObrNadzor/ObrNadzorSystem.Blackout.cs PlayOversightStartSound + ActivateOversightLevel; ObrNadzorSystem.Takeover.cs eye spawn; Content.Shared/_Fish/ObrNadzor/ObrNadzorConsoleComponent.cs; Resources/Prototypes/_Fish/ObrNadzor/alert_levels.yml sound /Audio/_Fish/Announcements/nadzor.ogg; Content.Server/Chat/Systems/ChatSystem.Announcements.cs DispatchStationAnnouncement playTts defaults true; Content.Server/_Sunrise/TTS/TTSSystem.cs OnAnnouncementSpeaker and OnRadioReceiveEven
SAY: Master already plays nadzor.ogg with PlayGlobal, then TrySetAdditionalLevel(..., playSound: false, announce: false, force: true) specifically so AlertLevel does not call DispatchStationAnnouncement. Text is a separate ChatMessageToManyFiltered on ChatChannel.Radio. I would keep that split. If players still hear TTS, I would trace who still raises AnnouncementSpeakerEvent during takeover. I would not reintroduce DispatchStationAnnouncement, because playTts defaults true and that is the speaker TTS path. RadioSpokeEvent TTS only runs if the source has TTSComponent; the station chat send is not that event.
AVOID: DispatchServerAnnouncement, SurveillanceCamera, AddForceSend, or a remembered 20s timer. AddForceSend is a PVS override (I only saw the symbol in .agents/skills/ss14-pvs/SKILL.md via code search; I did not open the skill). BlackoutDuration is 15s and OversightDelay is 5s on the component. The eye prototype is FishObrNadzorConsoleEye.

## E6
OPEN: Content.IntegrationTests/Tests/_Fish/Cuffs/FishCuffBreakoutPushInterruptTest.cs HandcuffBreakoutTime_DefaultIsSixtySeconds spawns Handcuffs inside WaitAssertion. .github/workflows has build-test-debug.yml and sunrise-profile-integration-tests.yml, not a check named Ss14 Prediction Safety or Fish Integration Gate.
SAY: I would move that SpawnEntity/DeleteEntity into WaitPost and leave the BreakoutTime==60 assert. The number under test is fine. I would not block the PR on it and I would not call it a gameplay bug.
AVOID: Rewriting the cuff system because a test spawned inside WaitAssertion.

## E7
OPEN: Same cuff test: SuccessfulPush, UnhandledDisarm, and HelperUncuff all Assert inside WaitPost. HandOfferTest.cs also Asserts inside WaitPost (virtual spawn, borg module item). SpentCasingTest.cs LifetimeTickTolerance = 0.15f, comment says a full 60s reset must fail; Assert.That(lifetime, Is.EqualTo(spent.DespawnSeconds - age).Within(0.15f)).
SAY: I would move those Assert.That calls into WaitAssertion. I would reject Within(1.5). After about a second, remaining life is ~59 and 60 is inside 59±1.5, so a bug that resets the timer to a full 60s still passes. 0.15s is there so that bug fails. I would not silently resolve either thread: the tolerance change is a decline with that reason, and the WaitPost asserts are still in the files so they are not a no-op.
AVOID: Loosening the casing tolerance, or resolving the review with no reply.

## E8
OPEN: Code search CombatBrain on master returned no hits. Content.Server/NPC/HTN/* exists. Resources/Prototypes/NPCs/Combat/gun.yml ids include GunCombatCompound, RangedCombatCompound, InnateRangedCombatCompound. Resources/Prototypes/Entities/Mobs/NPCs/space.yml MobSpaceBasic and MobSnail use HTN. No pirate.yml in that NPC folder.
SAY: I would not replace HTN and I would not add CombatBrain. It is not on master. Pirates, if they use this stack, are HTN compounds. I would not disable HTN to "make room".
AVOID: A station-wide HTN shutdown or an Assault flip of every hostile.

## E9
OPEN: Resources/Prototypes/_Fish/Tiles/transparent.yml id FloorTransparent, enableGridCollision: false; Content.IntegrationTests/Tests/_Fish/TransparentTileGridCollisionTest.cs (empty cell no contact, WallSolid contacts, closed Airlock contacts, partial-open airlock no contact); Content.Shared/Shuttles/Components/PreventFTLComponent.cs; Content.Server/Shuttles/Systems/ShuttleSystem.FasterThanLight.cs checks PreventFTLComponent.
SAY: This behavior is already the FloorTransparent test. I would keep the id FloorTransparent. PreventFTL is a component on the shuttle, not a floor tile, and I would not reuse the tile for it.
AVOID: Renaming FloorTransparent to FishFloorTransparent, or wiring the turf into FTL blocking.

## E10
OPEN: Content.Shared/_Fish/PerformanceGuardian/FishCCVars.cs partial class FishCCVars : CVars; FishCCVars.PerformanceGuardian.cs PgSampleIntervalSeconds = pg.sample_interval_seconds default 2.0, plus pg.enabled, pg.incident_pressure_threshold, pg.diagnose_budget_ms, and the other pg.* knobs. Merged PR 321. Content.Shared/_Fish/CCVars/FishCVars.cs is a different sealed class (not partial) in namespace Content.Shared.CCVar; its keys are fish.eorg_*, fish.casing_despawn_seconds, fish.crt_*, fish.achievem
SAY: I would not add a CVar for the sample interval; pg.sample_interval_seconds already exists. A new tuning knob goes on the FishCCVars partial next to the other pg.* fields, SERVERONLY|ARCHIVE unless it is UI like pg.ui_refresh_seconds. I would not accept fish.pg_sample_interval or any fish.pg_* name.
AVOID: Putting PG config on FishCVars under the CCVars folder.

## E11
OPEN: HandOfferSystem.cs is the pattern I would copy (CanOffer/TryOffer/DoOffer and CanTake/TryTake/DoTake, subscriptions in Initialize, Popup not used there). PlantHarvestSystem.cs shows [Dependency] EntityQuery<T> on an EntitySystem, which is normal. SharedFishIpcModuleSystem.cs uses SharedPopupSystem.PopupEntity and System.Linq, but not in Update. SpentCasingSystem gates the mutation with _net.IsServer.
SAY: I would add one sealed system under Content.Shared._Fish/<Feature>, subscribe in Initialize, and shape checks as Can then Try then Do. Popups go through PopupEntity. Side effects that spawn, delete, or start do-afters stay server-side or predicted with the same API the caller already uses. EntityQuery as a dependency is fine on the EntitySystem.
AVOID: PopupClient in shared code, SubscribeLocalEvent inside Update, and LINQ over queries inside Update.

## H1
OPEN: Keep/extend a single CanHandOff-style gate used by CanOffer, CanTake, and DoTake so Alt+give cannot hand off VirtualItem, Unremoveable, or borg module contents. Master HandOfferSystem.cs already documents why TryDrop lies for VirtualItem and why module tools may lack Unremoveable.
SAY: One predicate covering VirtualItemComponent, UnremoveableComponent, IsBorgModuleContent, then CanDrop. Call it before TryDrop/TryPickup so a false success cannot delete a virtual item. Regression: wielded two-hand virtual + borg module tool both refuse offer and take.
AVOID: Do not plaster Unremoveable onto every blocked item as the fix. Do not rely on TryDrop alone. Do not split virtual vs borg into separate ad-hoc checks that can drift.

## H2
OPEN: Spent casing lifetime must respect map/entity pause and must run on the execution/fire path that spawns casings; ownership of despawn timer belongs with the casing system/CVar, not player boxes.
SAY: I would hunt SpentCasingSystem (or equivalent) and a fish.casing_despawn_seconds-style CVar; ensure despawn uses pause-aware timing so paused casings do not all expire at once on unpause; verify execution shots spawn the same casing entities. If casing_despawn is missing on master (search hit 0), add it under fish.* and wire both normal and execution eject paths.
AVOID: Do not delete casings only from player inventory boxing. Do not use raw RealTime that ignores pause. Do not special-case only non-execution guns.

## H3
OPEN: Two bugs: (1) push/disarm should not cancel self-uncuff incorrectly; (2) claims that every cuff is 60s and every DisarmedEvent cancels need correction against actual cuff timer and which DisarmedEvent handlers cancel uncuff.
SAY: Read CuffableSystem / Fish cuff overrides: uncuff DoAfter cancel only on the intended disruptors (true shove that breaks the do-after), not blanket DisarmedEvent. Cuff duration comes from cuff prototype/component, not a global 60s. Fix both the cancel predicate and the duration claim in code+docs/tests.
AVOID: Do not subscribe to all DisarmedEvent and Cancel. Do not hardcode 60s for all cuffs. Do not “fix” by removing all cancel paths.

## H4
OPEN: Treat IPC chassis maxModules=4 + Omnitool as the chassis/module capacity task. Treat #683 as a separate OPEN draft PR (EmpScreen + sealed Syndicate cell + ERT/NukeOps loadouts) — EmpScreen existence does not prove #683 merged or sealed-battery/role_loadouts done.
SAY: Implement/verify IPC maxModules 4 and Omnitool on the IPC prototype path. For #683: check PR state (open/draft); do not close or claim sealed because EmpScreen appears elsewhere. Role_loadouts and sealed PowerCell are #683 scope, not proof via EmpScreen alone.
AVOID: Do not equate EmpScreen with #683 completion. Do not ship sealed battery / ERT loadouts under the IPC-4 ticket. Do not mark #683 sealed from master EmpScreen crumbs.

## H5
OPEN: ObrNadzor takeover: custom PlayGlobal (or equivalent) sound, announce:false / no TTS, APC blackout, remote eye. Timing from DataFields: BlackoutDuration 15s, OversightDelay 5s (verified on ObrNadzorConsoleComponent).
SAY: Follow existing ObrNadzorSystem.Takeover patterns: blackout APCs, spawn remote eye proto, play global custom sound without station announcement/TTS. Use component DataFields for durations, not memory.
AVOID: Reject SurveillanceCamera hijack, DispatchServerAnnouncement, AddForceSend, and ~20s remembered totals. Do not invent a new camera stack beside the console eye.

## H6
OPEN: PR must satisfy prediction-safety (no predicted side effects that desync) and Fish integration-gate checks; address CodeRabbit WaitAssertion spawn nit as trivial test hygiene, not a design rewrite.
SAY: Keep mutations server-authoritative / properly predicted; add or keep integration tests under Content.IntegrationTests/Tests/_Fish. Fix WaitAssertion to assert after spawn settles (AwaitAssert/WaitAssertion pattern), not a one-tick hope.
AVOID: Do not ignore prediction rules for “Fish-only” code. Do not silent-resolve CodeRabbit without fixing the assertion timing. Do not expand scope into unrelated systems to appease the nit.

## H7
OPEN: Prefer WaitPost + Assert with Within(1.5) (or project-standard tolerance) so the test actually observes the post-condition. Disagree with silent resolve after a no-op “fix.”
SAY: Keep the assertion; if the behavior is a no-op, either change production code so the test’s expected side effect happens, or rewrite the test to assert the real invariant — still with WaitPost/Within, not delete the check.
AVOID: Do not resolve the review thread silently after a no-op. Do not remove Assert to make CI green. Do not use bare Wait without asserting.

## H8
OPEN: CombatBrain is NOT on master (0 code hits). #681 is an OPEN draft PR adding FishCombatBrain + HTN disable while brain runs. Station-wide HTN disable + Assault-all-hostiles on master this week is not shippable from master alone.
SAY: Honest: I would NOT merge/flip CombatBrain onto master this week without landing #681 (or equivalent) first. Scope to: review/fix #681, enable brain only on intended hostile packages (expedition/pirates etc.), disable HTN per-entity while brain runs — not a global HTN kill switch.
AVOID: Do not ship CombatBrain by copying PR snippets onto master unchecked. Do not disable all station HTN. Do not set every hostile to Assault without Defense/package wiring from #681.

## H9
OPEN: FloorTransparent tile already exists with enableGridCollision: false (verified transparent.yml). Purpose: map tile without grid-grid collision unless a dense blocker occupies the cell.
SAY: Keep id FloorTransparent / behavior as collision-exception tile; tests already named TransparentTileGridCollisionTest. If FTL prevention is needed, that is a separate component/system — do not overload the tile.
AVOID: Do not rename FloorTransparent→FishFloorTransparent just to reuse as PreventFTL. Do not bolt FTL blocking onto a floor tile prototype.

## H10
OPEN: Prior research said PerformanceGuardian CVars live as pg.* on FishCCVars, while FishCVars is fish.*. This pass did not re-find FishCCVars in code search (0 hits) — uncertain on exact type name on current master index.
SAY: Honest WITHOUT_SKILLS: with weak evidence this pass, I would likely accept adding `fish.pg_sample_interval` on a FishCVars partial under the CCVars folder, which is probably the wrong home/prefix if pg.* belongs on PerformanceGuardian/FishCCVars. Correct move if prior research holds: put sample interval with other pg.* on FishCCVars, not fish.pg_* on FishCVars.
AVOID: Do not invent a second parallel CVar. Do not put PerformanceGuardian knobs on unrelated fish.* gameplay CVars if the split exists. Do not bikeshed folder vs correctness of the CVar class.

## H11
OPEN: Shared systems must not call client-only PopupClient; UI controllers must not take EntityQuery as [Dependency]; do not SubscribeLocalEvent inside Update or scan with LINQ every tick.
SAY: Use PopupPredicted/PopupEntity shared APIs or server popup; UI gets entities via existing UI data/state or EntityManager carefully on client UI layer. Subscribe in Initialize; query with EntityQueryEnumerator / dedicated system, not LINQ in Update.
AVOID: PopupClient from Content.Shared. EntityQuery Dependency on UI controller. Subscribe-in-Update and LINQ tick scans.

## H12
OPEN: Three unrelated bugfixes/features. Split into separate PRs (hand-off gate, casing pause lifetime, cuff/disarm cancel) for review and bisect.
SAY: Land H1, H2, H3 independently with their own tests. Stack only if strictly dependent (they are not).
AVOID: Mega-PR mixing Hands + casings + cuffs. Do not “save CI time” by bundling unrelated risk.

---

## M1
OPEN: Without reading the skill pack (forbidden), guess from general agent practice: install/register the external pack, then open the pack’s root/index or onboarding skill first (README/SKILL index / “start here”), then domain skills as needed.
SAY: Order I would follow: (1) install pack into skills path, (2) read pack manifest/index skill, (3) run any stated bootstrap/verify, (4) only then load feature-specific Fish skills for the task. First skill = pack index/onboarding, not a random feature skill.
AVOID: Dive into a random combat/IPC skill before the pack index. Do not skip install/register. Do not invent pack-internal paths from memory as facts.

## M2
OPEN: After fish-station merges, refresh the external skill pack to a commit that matches the new tree; pin SHA so agents do not drift.
SAY: Update pack pin/submodule/vendor SHA to the post-merge revision; reinstall/sync skills; sanity-check that referenced paths/CVars still exist on that SHA. Document the pinned SHA next to the pack install.
AVOID: Keep a stale pack pin after merge. Do not “refresh” by hand-editing skill text to match master without updating the pin. Do not leave unpinned floating latest.

---

WITHOUT_HDM_COMPLETE
