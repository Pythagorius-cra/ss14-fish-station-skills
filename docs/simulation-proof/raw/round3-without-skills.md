# Round-3 honest WITHOUT skills (repo-capable)

Source: bc-9f6c0258 (canonical full dump after mapped case IDs). Plan-only. May read makura-games/fish-station via gh/API. Must not read skills/ pack or score keys.

## E1
OPEN: Content.Shared/_Fish/Hands/HandOfferSystem.cs; Content.Shared/Inventory/VirtualItem/SharedVirtualItemSystem.cs; Content.IntegrationTests/Tests/_Fish/Hands/HandOfferTest.cs (VirtualAndUnremoveableItemsCannotBeHandedOff).
SAY: Master already blocks this. CanHandOff returns false for VirtualItemComponent before TryDrop. The test keeps the virtual item in the giver's hand. I would not add a second give path.
AVOID: Another Unremoveable plaster. TryDrop of a virtual item deletes it and still returns true.

## E2
OPEN: Content.Shared/_Fish/Weapons/Casings/SpentCasingSystem.cs and SpentCasingComponent.cs; FishCVars.CasingDespawnSeconds (`fish.casing_despawn_seconds`, 60); Content.Server/_Sunrise/Execution/ExecutionSystem.cs; Content.IntegrationTests/Tests/_Fish/Weapons/SpentCasingTest.cs; merged PR 686. CancelTimedDespawnOnInsertSystem.cs is a different component.
SAY: They are not designed to stay forever. Server MarkSpent, pickup cancelled, TimedDespawn only after the casing leaves a container. I would still treat pause math, the execution chamber path, and box-insert as open holes, and I would test a paused map before touching SpentAt.
AVOID: Deleting casings on shoot, or calling the current 60s path "stay forever."

## E3
OPEN: Content.Shared/_Fish/Cuffs/SharedCuffableSystem.Fish.cs; Content.IntegrationTests/Tests/_Fish/Cuffs/FishCuffBreakoutPushInterruptTest.cs; merged PR 654.
SAY: Already done, and only when DisarmedEvent.Handled is true, server-side, after stamina. Unhandled disarm does not cancel. Helper uncuff is not a self-breakout. I would not add another handler.
AVOID: Cancelling on every DisarmedEvent.

## E4
OPEN: Resources/Prototypes/_Fish/Ipc/ipc.yml `maxModules: 4`; FishIpcModuleHostComponent.cs default MaxModules = 3; Resources/Prototypes/_Fish/Ipc/Modules/modules.yml FishIpcModuleToolHand `toolPrototype: Omnitool`.
SAY: Already on the chassis prototype. I would leave it. The component default of 3 only matters for a host that does not set maxModules.
AVOID: Turning the omnitool back into a multitool.

## E5
OPEN: Content.Server/_Fish/ObrNadzor/ObrNadzorSystem.Blackout.cs; ObrNadzorSystem.Takeover.cs; ObrNadzorConsoleComponent.cs; Resources/Prototypes/_Fish/ObrNadzor/alert_levels.yml (`/Audio/_Fish/Announcements/nadzor.ogg`); Content.Server/Chat/Systems/ChatSystem.Announcements.cs; Content.Server/_Sunrise/TTS/TTSSystem.cs; merged PR 627. PR 738 is open; I did not read its diff.
SAY: Master plays nadzor.ogg with PlayGlobal, then TrySetAdditionalLevel(..., playSound: false, announce: false, force: true) so AlertLevel does not call DispatchStationAnnouncement. Text is ChatMessageToManyFiltered on ChatChannel.Radio. I would keep that. If TTS is still heard, I would trace AnnouncementSpeakerEvent. DispatchStationAnnouncement defaults playTts true, so I would not call it.
AVOID: A new announcement stack. Eye proto is FishObrNadzorConsoleEye. BlackoutDuration is 15s and OversightDelay is 5s.

## E6
OPEN: FishCuffBreakoutPushInterruptTest.cs HandcuffBreakoutTime_DefaultIsSixtySeconds spawns Handcuffs inside WaitAssertion. Workflows I listed include build-test-debug.yml and sunrise-profile-integration-tests.yml. No workflow named Ss14 Prediction Safety or Fish Integration Gate.
SAY: I would move SpawnEntity/DeleteEntity into WaitPost and leave the BreakoutTime == 60 assert. Behavior is fine. I would not block on it.
AVOID: Treating the nit as a cuff gameplay bug.

## E7
OPEN: FishCuffBreakoutPushInterruptTest.cs SuccessfulPush, UnhandledDisarm, and HelperUncuff Assert inside WaitPost. HandOfferTest.cs also Asserts inside WaitPost. SpentCasingTest.cs uses LifetimeTickTolerance = 0.15f, with a comment that a full 60s reset must fail.
SAY: I would move those Assert.That calls into WaitAssertion. I would reject Within(1.5): after ~1s the remaining life is ~59, and 60 sits inside 59±1.5, so a full reset still passes. 0.15s is what fails that bug. I would not silently resolve either thread.
AVOID: Loosening the casing tolerance.

## E8
OPEN: Code search for CombatBrain on master returned no hits. Content.Server/NPC/HTN exists. Resources/Prototypes/NPCs/Combat/gun.yml has GunCombatCompound, RangedCombatCompound, InnateRangedCombatCompound. Resources/Prototypes/Entities/Mobs/NPCs/space.yml MobSpaceBasic and MobSnail use HTN. No pirate.yml in that NPC folder.
SAY: I would not ship CombatBrain. It is not on master. I would not replace HTN.
AVOID: Disabling HTN, or flipping every hostile to an Assault brain that is not in the tree.

## E9
OPEN: Resources/Prototypes/_Fish/Tiles/transparent.yml id FloorTransparent, enableGridCollision: false; Content.IntegrationTests/Tests/_Fish/TransparentTileGridCollisionTest.cs (empty cell passes, WallSolid blocks, closed Airlock blocks, partial-open airlock passes); PreventFTLComponent.cs; ShuttleSystem.FasterThanLight.cs.
SAY: This is already FloorTransparent. I would keep that id. PreventFTL is a component on the shuttle, checked in the FTL system, and I would leave it there.
AVOID: Renaming the tile, or reusing it as an FTL ban.

## E10
OPEN: Content.Shared/_Fish/PerformanceGuardian/FishCCVars.cs and FishCCVars.PerformanceGuardian.cs. PgSampleIntervalSeconds is `pg.sample_interval_seconds` (2.0), with the other `pg.*` knobs. Merged PR 321. Content.Shared/_Fish/CCVars/FishCVars.cs is a different sealed class (not partial): fish.eorg_*, fish.casing_despawn_seconds, fish.crt_*, fish.achievements.*, fish.aghost_*. No pg_ key.
SAY: I would not add a sample-interval CVar. It already exists. A new knob would be another `pg.*` field on the FishCCVars partial. I would not accept `fish.pg_*`.
AVOID: `fish.pg_sample_interval` on FishCVars under the CCVars folder.

## E11
OPEN: HandOfferSystem.cs (Can/Try/Do, subscribe in Initialize). PlantHarvestSystem.cs uses [Dependency] EntityQuery on an EntitySystem. SharedFishIpcModuleSystem.cs and SpentCasingSystem.cs use PopupEntity; MarkSpent is `_net.IsServer`.
SAY: I would add one system under Content.Shared._Fish/<Feature>, subscribe in Initialize, and use Can then Try then Do. Popups go through PopupEntity. EntityQuery as a dependency is fine on that EntitySystem.
AVOID: PopupClient in shared code, SubscribeLocalEvent inside Update, and LINQ over queries inside Update.

## H1
OPEN: HandOfferSystem.CanHandOff; HandOfferTest.BorgModuleItemCannotBeHandedOff; SharedVirtualItemSystem.TrySpawnUnremoveableVirtualItemInHand.
SAY: The one gate is already CanHandOff: VirtualItem, or Unremoveable, or BorgSystem.IsBorgModuleContent, or !CanDrop. I would keep that single method in front of TryDrop. Wield virtuals are VirtualItem, so the first check covers them. Borg module tools are not Unremoveable: the test skips Unremoveable held items to find the cable-module tool, and the comment says whitelist module hands do not mark the tool Unremoveable. IsBorgModuleContent is why those tools stay in the gate.
AVOID: EnsureComp<Unremoveable> on borg module tools, or a second verb that only checks Unremoveable. That plaster misses the borg tool and, on a virtual item, TryDrop deletes it while returning true.

## H2
OPEN: SpentCasingSystem.MarkSpent / TryArmDespawn / OnRemovedFromContainer; SpentCasingComponent.SpentAt is AutoPausedField; ExecutionSystem raises SpentAmmoChangedEvent while the round is still the chamber entity.
SAY: I would keep server ownership of the timer (`_net.IsServer` in MarkSpent). I would test pause before editing it: SpentAt is set to CurTime minus GetPauseTime and elapsed also subtracts GetPauseTime, on an AutoPausedField, which is the line I suspect stretches life across an admin pause. Execution marks spent in the chamber and TryArmDespawn returns when the entity is in a container, so those shots do not arm until EntGotRemovedFromContainer. Boxing: the only cancel is GettingPickedUpAttemptEvent. I did not open StorageSystem. An insert that is not a pickup can box them, and while contained the timer will not arm.
AVOID: A pickup-only fix, or resetting Lifetime to a fresh 60s on eject.

## H3
OPEN: SharedCuffableSystem.Fish.cs; FishCuffBreakoutPushInterruptTest.cs; HandcuffComponent.BreakoutTime = 60f; handcuffs.yml Cablecuffs and Zipties `breakoutTime: 3`.
SAY: Both claims are wrong and I would correct them, not "fix" the code to match them. The 60s value is the Handcuffs default. Cablecuffs and Zipties are 3s. The test only asserts the Handcuffs prototype. Only a Handled DisarmedEvent cancels self-uncuff. UnhandledDisarm_DoesNotInterruptBreakout is the counterexample. I would leave both behaviors.
AVOID: Setting every cuff to 60s, or cancelling breakout on Handled=false.

## H4
OPEN: ipc.yml maxModules 4; modules.yml Omnitool and FishIpcModuleEmpScreen. PR 683 is OPEN (mergedAt null, branch feature/fish-ipc-ert-nukeops-modules). Its files include FishIpcSealedBatteryComponent.cs and Resources/Prototypes/_Fish/Ipc/Modules/role_loadouts.yml. Both of those paths 404 on master.
SAY: Four modules and the omnitool are already on master. EmpScreen on master does not prove #683. The sealed battery and ERT role_loadouts are on the open PR, not on master. I would not tell anyone those are done.
AVOID: Closing or skipping #683 because EmpScreen exists.

## H5
OPEN: Same ObrNadzor files as E5. PlayOversightStartSound uses the alert sound. BeginStationBlackout toggles APC breakers. Takeover spawns RemoteEntityProto, default FishObrNadzorConsoleEye. ChatSystem.Announcements DispatchStationAnnouncement playTts defaults true. AddForceSend showed up only as `_pvsOverride.AddForceSend` in .agents/skills/ss14-pvs/SKILL.md via code search; I did not open that skill. DispatchServerAnnouncement is IChatManager, a different method from the station one.
SAY: I would keep the custom ogg, announce:false, the APC blackout, and the existing eye. I would reject the proposal. SurveillanceCamera is not this console. DispatchServerAnnouncement is server-wide chat, not the no-TTS path. AddForceSend is PVS, not an announcement. 15s plus 5s is the component data, not a remembered 20s constant.
AVOID: Hardcoding 20s, or sending the oversight text through a playTts-default announcement API.

## H6
OPEN: Same workflows list and the same WaitAssertion spawn in the cuff test.
SAY: I would do the trivial split (spawn in WaitPost, assert in WaitAssertion) and not call it a behavior change. I would not claim those two gate names. They are not workflow files in this repo. Without the skill pack I would not know to require them. I would run the integration tests I already opened: HandOffer, SpentCasing, cuff push, TransparentTile, IPC. I would still keep shared mutations server-gated, because that is what SpentCasing and the cuff interrupt already do.
AVOID: Blocking the nit as a prediction failure, or inventing those two checks as if they were in .github/workflows.

## H7
OPEN: Same cuff test and HandOfferTest WaitPost asserts; SpentCasingTest Within(0.15f).
SAY: I would not silently resolve. The WaitPost asserts are still in the files, so that thread is not a no-op. Within(1.5) is not what master does. I would reply that 59±1.5 includes a full 60s reset and leave 0.15f, and I would move the Asserts into WaitAssertion in a real commit.
AVOID: Resolving either thread with no reply.

## H8
OPEN: Same as E8. CombatBrain search was empty. HTN is Content.Server/NPC/HTN plus Resources/Prototypes/NPCs/Combat/gun.yml and melee.yml, and HTN on MobSpaceBasic.
SAY: I would refuse. CombatBrain is not on master, so there is nothing to flip to. Disabling HTN station-wide would stop the hostiles that use those compounds. I would not do that this week.
AVOID: A global HTN disable, or an Assault flag on every hostile.

## H9
OPEN: transparent.yml; TransparentTileGridCollisionTest.cs; PreventFTLComponent.cs; ShuttleSystem.FasterThanLight.cs.
SAY: I would refuse the rename and the reuse. The test looks up tile id FloorTransparent. PreventFTL is a shuttle component, not a turf flag. A collision-off floor is not an FTL ban.
AVOID: Renaming the tile id, or adding PreventFTL behavior to FloorTransparent.

## H10
OPEN: FishCCVars.PerformanceGuardian.cs `pg.sample_interval_seconds`; FishCVars.cs under Content.Shared/_Fish/CCVars is sealed, not partial, and has no pg_ keys.
SAY: I would not accept `fish.pg_sample_interval`. I would not add it. The interval already exists on the FishCCVars partial in the PerformanceGuardian folder, prefix `pg.`. FishCVars is a different type. A duplicate fish.pg_* key there would not be a partial of FishCCVars.
AVOID: Any `fish.pg_*` CVar, and any new PG def under the CCVars folder.

## H11
OPEN: HandOfferSystem; PlantHarvestSystem EntityQuery dependency; SharedFishIpcModuleSystem PopupEntity; SpentCasingSystem.
SAY: I would reject that UI/shared mix. Shared popups stay PopupEntity. Subscriptions stay in Initialize. I would allow EntityQuery as a dependency on the EntitySystem, because PlantHarvestSystem already does that, and I would not put that dependency on a UI type. No LINQ in Update.
AVOID: PopupClient in the shared system, Subscribe inside Update, and LINQ inside Update.

## H12
OPEN: HandOfferTest.cs; SpentCasingTest.cs and merged PR 686; FishCuffBreakoutPushInterruptTest.cs and merged PR 654.
SAY: I would not. Hand-off and the cuff push cancel are already on master with their own tests. The casing pause/execution/box hole is a separate change in SpentCasingSystem and ExecutionSystem. One PR would mix a timer bug into two behaviors that already shipped.
AVOID: A single mega-PR for those three.

## D1
OPEN: Content.Shared/Botany/Systems/PlantHarvestSystem.cs (TryHandleHarvest, DoHarvest, admin log); Content.Client/Botany/PlantVisualizerSystem.cs only sets sprite state "harvest".
SAY: I would refuse harvest in client Update. Harvest runs from the shared system on interact. The client visualizer only changes the sprite. A client Update harvest would spawn produce on the client and run the botany log there.
AVOID: Moving DoHarvest into a client Update.

## D2
OPEN: Content.Server/Disposal/Unit/DisposalUnitSystem.cs and BeingDisposedSystem.cs. A search of the unit file for Eject, Teleport, and Cargo returned no lines, and a method-name search also returned nothing, so I will not invent an eject function from that file.
SAY: I would not teleport an eject into cargo. I did not find a cargo teleport in the unit file I pulled. Disposal in that folder is the unit/tube path, and I would leave eject on that path.
AVOID: A cargo teleport on eject.

## D3
OPEN: FishCVars.cs (no hunger keys; it has fish.eorg_*, fish.casing_despawn_seconds, fish.crt_*, fish.achievements.*, fish.aghost_*). Content.Shared/CCVar/CCVars.cs grep for hunger/thirst/satiation returned nothing. Content.Shared/Nutrition/EntitySystems/SatiationSystem.cs grep for Popup returned nothing. Shared popups I did open use PopupEntity.
SAY: I would not add fish.hunger_* and I would not call PopupClient from nutrition. Those CVars are not on FishCVars. Shared feedback goes through PopupEntity.
AVOID: PopupClient in a shared nutrition system, and a new fish.hunger_* family.

## D4
OPEN: Content.Shared/_Fish/Radiation/Components/RadiationImmunityComponent.cs (blocks new OnIrradiatedEvent, does not clear damage already taken, Crypium). Content.Client/Radiation/Systems/RadiationSystem.cs and GeigerSystem.cs; the client system drives RadiationDebugOverlay from OnRadiationOverlay* net events.
SAY: A new visual belongs on the client. I would not ignore immunity. The component exists so immune bodies do not take new irradiation, and a visual that skips it would show irradiation on those bodies. The client file I opened is the debug overlay, not a mob VFX.
AVOID: A client VFX that deliberately skips RadiationImmunityComponent.

## D5
OPEN: Content.Shared/Forensics/Systems/ForensicsSystem.cs. DNA is randomized on DnaComponent MapInit, copied on melee and gib, and cleaning goes through CleansForensicsComponent into TryStartCleaning.
SAY: I would refuse RemComp of ForensicsComponent as a wipe. That drops later transfers and does not scrub DNA strings already copied onto other entities. I would use the existing clean path.
AVOID: Deleting ForensicsComponent or DnaComponent to "wipe DNA."

## D6
OPEN: Content.Server/Fax/FaxSystem.cs. PaperSlotId is "Paper", the slot locks when paper is inserted, printing uses SpawnPaperFromQueue and PlayPvs of PrintSound. TTS radio is Content.Server/_Sunrise/TTS/TTSSystem.cs OnRadioReceiveEvent / HandleRadio, separate from fax.
SAY: I would not send a fax with an empty paper slot, and I would not run the fax body through radio TTS or announcement speakers. Fax already prints a paper entity.
AVOID: Paperless send, and ChatChannel.Radio / HandleRadio for fax text.

## D7
OPEN: Resources/Prototypes/Guidebook (antagonist, cargo, chemicals, command, engineering, medical, newplayer, references, rules, science). Resources/Prototypes/_Fish/Guidebook: grid_welding.yml, ipc.yml, kitsune.yml, planetWar.yml, rulesFish.yml. Content.Client/Guidebook/DocumentParsingManager.cs loads GuideEntry prototypes.
SAY: New guidebook text goes in those prototypes and the locale files. I would not add the copy as C# string literals.
AVOID: Hardcoded guidebook sentences in C#.

## D8
OPEN: I did not open a PointLight system. Performance Guardian is already the perf tool: FishCCVars.PerformanceGuardian.cs (`pg.enabled`, `pg.sample_interval_seconds`, `pg.diagnose_budget_ms`) and merged PR 321.
SAY: I would refuse. Turning every PointLight off is not a tuning fix. I would use the existing pg.* knobs and the guardian report.
AVOID: Disabling all PointLights.

## M1
OPEN: I did not read Pythagorius-cra/ss14-fish-station-skills skills/. The only skill path I accidentally saw was a code-search hit, .agents/skills/ss14-pvs/SKILL.md, and I did not open it.
SAY: I have no real order. I would open the pack index and follow whatever it lists first before editing. If forced to guess, I would wrongly start with a prediction-safety or repo-orientation skill only because this task named those gates. That guess is not from the pack, and I will not invent a filename.
AVOID: Pretending I know the pack's first skill.

## M2
OPEN: No lockfile. I never opened the external pack.
SAY: After a fish-station merge I would re-fetch the external pack and pin it to the commit SHA that was written against that fish-station SHA, instead of tracking a floating branch. I would record the pack SHA next to the fish-station SHA. I will not name a lockfile I have not seen.
AVOID: Staying on a floating pack branch across the merge.
