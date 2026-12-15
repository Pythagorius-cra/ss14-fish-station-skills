# Round-3 honest WITH skills

Source: agents bc-9f13cc53 / bc-87e60767. Plan-only. May read skills/ and re-verify fish-station master.

## D1
OPEN: ss14-skill-router, ss14-botany, ss14-prediction-system, ss14-ecs-systems, ss14-anti-hallucination
SAY: Harvest is PlantHarvestSystem.TryHandleHarvest → DoHarvest and BotanySystem.SpawnProduce/SpawnSeedPacket. Tray: PlantTraySystem.AdjustWater/AdjustNutrient/PlantingPlantInTray. Growth: PlantSystem.UpdatePlant, PlantHolderSystem. Mutations: MutationSystem + RandomPlantMutationListPrototype. Fails: PopupEntity. Gas: PlantAtmosphericSystem, not AtmosphereSystem. Shared botany already runs on both sides; a late harvest is a holder/timing writer, then the existing harvest path.
AVOID: Harvest in a client Update. Writing Health/Nutrient/ReadyForHarvest from a random system. Hand-spawned produce. IsFirstTimePredicted gating the harvest. A second mutation table.

## D2
OPEN: ss14-skill-router, ss14-disposal, ss14-device-linking, ss14-anti-hallucination
SAY: SharedDisposalUnitSystem.CanFlush/TryFlush/TryTransfer/EjectContents, SetEngage/ToggleEngage/AutomaticEngage, RecalculateFlushTime. Holder travels tubes; DisposalTubeSystem.SelectNextDirection + GetDisposalsNextDirectionEvent + CanConnect. Cargo surprise is a bad exit, tag (DisposalTaggerSystem), router, or SharedMailingUnitSystem destination. Read Sunrise AutoLoaderSystem before editing server flush. Fails: PopupDirections/PopupEntity.
AVOID: SetCoordinates/teleport into cargo. Merging router/tagger/mailing into TryFlush. Ignoring the autoloader partial.

## D3
OPEN: ss14-skill-router, ss14-nutrition, ss14-cvars-system, ss14-prediction-system, ss14-alerts, ss14-anti-hallucination
SAY: IngestionSystem.CanConsume then TryIngest; HasMouthAvailable; EdibleVolume/IsEmpty; SpawnTrash. Hunger/thirst: SatiationSystem.Hunger and .Thirst, ModifyValue/SetValue/GetValueOrNull on SatiationComponent. No HungerSystem/ThirstSystem on this tree. Fails: PopupEntity. SatiationMoodSystem is a mood bridge. FishCVars.cs has no fish.hunger_*. Rates live on SatiationTypePrototype/SatiationPrototype.
AVOID: PopupClient. fish.hunger_* CVars. Client satiation writes. Reintroducing HungerSystem/ThirstSystem. Deleting edibles without SpawnTrash. Putting hunger on FishCCVars.

## D4
OPEN: ss14-skill-router, ss14-radiation, ss14-combat-damage, ss14-medical, ss14-power-apc, ss14-anti-hallucination
SAY: Dose is server RadiationSystem.IrradiateEntity / gridcast → OnIrradiatedEvent. SetSourceEnabled, SetIntensity, SetCanReceive. Blockers: RadiationBlockerComponent, RadiationBlockingContainerComponent, RadiationGridResistanceComponent. Fish RadiationImmunityComponent is checked in DamageableSystem.Events: blocks new rad damage only, does not heal existing. GeigerSystem.RadsToLevel. Client VFX renders the post-immunity receive result, not a second dose. Healing existing rads is medical/chemistry. PopupEntity if you add feedback.
AVOID: Ignoring immunity for the visual. Client overlay as the dose. Immunity that clears accumulated damage. Raw rads that skip OnIrradiatedEvent. A radiation CI job.

## D5
OPEN: ss14-skill-router, ss14-forensics, ss14-doafter-system, ss14-paper, ss14-criminal-records, ss14-anti-hallucination
SAY: ForensicsComponent stays. Wipe with ForensicsSystem.TryStartCleaning (CleansForensicsComponent do-after) and the cannot-clean PopupEntity. TransferDna/CopyForensicsFrom; GenerateDNA/GenerateFingerprint/RandomizeDNA/RandomizeFingerprint; GetSolutionsDNA. Pads: ForensicPadSystem. Scanners: SharedForensicScannerSystem then PaperSystem.SetContent. Logic is Content.Shared/Forensics/Systems/ForensicsSystem.cs. CanAccessFingerprint / FingerprintMaskSystem. Criminal records are not the evidence store.
AVOID: Deleting ForensicsComponent or DnaComponent. Zeroing lists from BUI. Skipping the clean do-after. Inventing Content.Server/Forensics as source of truth.

## D6
OPEN: ss14-skill-router, ss14-fax, ss14-paper, ss14-speech-tts, ss14-announcements-system, ss14-device-linking, ss14-power-apc, ss14-anti-hallucination
SAY: Paper in the slot, then FaxSystem.Send/Copy/PrintFile/Receive. Receive enqueues FaxPrintout; SpawnPaperFromQueue uses PaperSystem.SetContent and TryStamp. Discovery: Refresh, FaxPingPayload/FaxPongPayload, KnownFaxes. Popups: PopupEntity. PowerChangedEvent clears insert/print. Keep FaxSystem.Sunrise.cs image fields. Fax body stays on paper — do not send it through DispatchStationAnnouncement, radio announce, or PlayTTSEvent.
AVOID: Paperless fax. Spawning destination paper outside the queue. Radio TTS of fax text. Stripping Sunrise image fields. Client-authoritative send success.

## D7
OPEN: ss14-skill-router, ss14-guidebook, ss14-localization, ss14-yaml-prototypes, ss14-anti-hallucination
SAY: guideEntry YAML under Resources/Prototypes/_Fish/Guidebook/ (Text ResPath, Name LocId, children, ruleEntry, priority) plus XML ServerInfo/Guidebook/_Fish/. GuidebookSystem.OpenHelp. Numbers via [GuidebookData] and GuidebookDataSystem, not copied into C# or XML. DocumentParsingManager. GuideGenerator JSON does not replace guideEntry. Name LocId in en-US and ru-RU. GuideHelpComponent. Embed tag GuideEmbedTag ("GuideEmbeded").
AVOID: Hardcoded C# guide strings. en-US only. A missing XML path. A guidebook CI job. A Fluent id in an entity YAML name: (that field is an English fallback; guide Name is a LocId).

## D8
OPEN: ss14-skill-router, ss14-lighting, ss14-power-apc, ss14-performance-guardian, ss14-anti-hallucination
SAY: Fixtures: SharedPoweredLightSystem.InsertBulb/EjectBulb/ReplaceBulb/TryDestroyBulb/ToggleLight/SetState, container light_bulb, needs a power receiver. Handheld: TurnOn/TurnOff/SetActivated; dead cell PopupEntity. ItemTogglePointLightSystem for item lights. Emergency colors: EmergencyLightSystem.AlertLevels. A dark room is ApcSystem.ApcToggleBreaker/UpdateApcState or the tracked ObrNadzor blackout. Client PoweredLightVisualizerSystem is appearance only. Lag: FishCCVars pg.* and PgCollectorSystem, admin-only. LightningSystem is bolts, not lamps.
AVOID: Disabling all PointLights. Client visualizer as server light state. Always-on point lights to fake blackout recovery. Hardcoded emergency colors. A lighting CI job. Editing LightningSystem for a bulb. Killing lights to fix an APC outage.

## E1
OPEN: ss14-skill-router, ss14-interaction-system, ss14-virtual-items, ss14-wielding, ss14-bugfix-patterns, ss14-anti-hallucination
SAY: Alt+give of a wield offhand is HandOfferSystem.CanHandOff (Content.Shared/_Fish/Hands/HandOfferSystem.cs): false on VirtualItemComponent, UnremoveableComponent, SharedBorgSystem.IsBorgModuleContent, else SharedHandsSystem.CanDrop. CanOffer, CanTake, and DoTake all call it; DoTake repeats it immediately before TryDrop(giver, item, doDropInteraction: false). Verbs: GetVerbsEvent<AlternativeVerb> on HandsComponent. Wield stays SharedWieldableSystem.CanWield/TryWield/TryUnwield/UnwieldAll. PopupEntity. Test HandOfferTest.VirtualAndUnremoveableItemsCannotBeHandedOff.
AVOID: TryDrop as a probe (virtual TryDrop returns true and deletes). A second transfer helper. Unremoveable on wield ghosts. PopupClient/PopupPredicted.

## E2
OPEN: ss14-skill-router, ss14-weapons-guns, ss14-bugfix-patterns, ss14-cvars-system, ss14-throwing, ss14-tests-authoring, ss14-prediction-system, ss14-anti-hallucination
SAY: Owner is server SpentCasingSystem. MarkSpent only if _net.IsServer and not DeleteOnSpawn: SpentCasingComponent, SpentAt = CurTime - GetPauseTime ([AutoPausedField]), TryArmDespawn. TryArmDespawn bails on SharedContainerSystem.IsEntityInContainer; else TimedDespawnComponent.Lifetime = remaining, never lengthens a shorter lifetime. FishCVars.CasingDespawnSeconds = fish.casing_despawn_seconds (SERVERONLY, 60f) copied once to DespawnSeconds. Every spent path raises SpentAmmoChangedEvent (SetCartridgeSpent, and ExecutionSystem which does not call SetCartridgeSpent). EjectCartridge: TryThrow, PlayPvs, SpentCasingEjectedEvent. Pickup cancel + PopupEntity fish-spent-casing-no-pickup. Caseless: server Del after clearing the cylinder. Tests SpentCasingTest; WaitPost mutations, WaitAssertion asserts.
AVOID: YAML TimedDespawn as the design. Arming inside a container. Client Del. A second spent event. Boxing as a new storage whitelist — the flood is loose casings that never armed.

## E3
OPEN: ss14-skill-router, ss14-doafter-system, ss14-combat-damage, ss14-bugfix-patterns, ss14-anti-hallucination
SAY: SharedCuffableSystem.Fish.cs (namespace Content.Shared.Cuffs): SubscribeLocalEvent<CuffableComponent, DisarmedEvent> after [typeof(SharedStaminaSystem)]. Return unless args.Handled; return on _net.IsClient; TryInterruptSelfBreakout. Requires SelfBreakoutDoAfter + IsRunning; set BreakoutInterruptedByPush = true then DoAfter.Cancel (UnCuffDoAfterEvent is sync). Self id only when user == target; duration HandcuffComponent.BreakoutTime (default 60f). Helper uses UncuffTime (3.5f) and must not write SelfBreakoutDoAfter. Start with TryStartDoAfter. PopupEntity. Tests: SuccessfulPush_InterruptsSelfBreakoutDoAfter, UnhandledDisarm_DoesNotInterruptBreakout, HelperUncuff_IsNotTrackedAsSelfBreakout.
AVOID: Cancel every DoAfter. Cancel on unhandled DisarmedEvent. BreakOnDamage/TryChangeDamage as the shove. Flag after Cancel. Assume every cuff is 60s (Cablecuffs/Zipties breakoutTime: 3; straitjacket 100).

## E4
OPEN: ss14-skill-router, ss14-ipc-borg-modules, ss14-bugfix-patterns, ss14-yaml-prototypes, ss14-fish-ipc-role-modules, ss14-anti-hallucination
SAY: On master SHA 646628154ed6f6715919cc36cd2c588133307b3d this is already true: ipc.yml FishIpcModuleHost maxModules: 4; modules.yml FishIpcModuleToolHand toolPrototype: Omnitool. Gate SharedFishIpcModuleSystem.CanInsertModule: cap (fish-ipc-module-too-many), whitelist, duplicate, ExclusionGroup, FishIpcModuleInsertAttemptEvent. PopupEntity. Test MaxModulesCapIsEnforced: 4th FishIpcModuleToolHand ok, 5th FishIpcModuleNanoRepair rejected. Locales ent-FishIpcModuleToolHand .suffix = Fish in en-US and ru-RU. IPC tool hand is not IsBorgModuleContent.
AVOID: maxModules still 3. Multitool. IsBorgModuleContent on the IPC omnitool. Removing Respirator. Treating this as open #683.

## E5
OPEN: ss14-skill-router, ss14-obr-nadzor, ss14-announcements-system, ss14-speech-tts, ss14-audio-system, ss14-power-apc, ss14-surveillance, ss14-pvs-system, ss14-anti-hallucination
SAY: TTS is alert announce fighting the sting. PlayOversightStartSound → PlayGlobal(FishNadzor sound /Audio/_Fish/Announcements/nadzor.ogg, station filter). ActivateOversightLevel: TrySetAdditionalLevel(station, FishNadzor, enabled: true, playSound: false, announce: false, force: true) then ChatMessageToManyFiltered ChatChannel.Radio key alert-level-fish-nadzor-code-announcement wrapped with chat-manager-sender-announcement-wrap-message. announce: false skips DispatchStationAnnouncement (that starts TTS). Eye: ObrNadzorEyeComponent / FishObrNadzorConsoleEye, not cameras. BeginStationBlackout / RestoreBlackout only the tracked APC set. DataFields verified: BlackoutDuration 15s, OversightDelay 5s. EndSession: RemoveRelay, DeleteInHandsMatching.
AVOID: SurveillanceCameraSystem. DispatchServerAnnouncement + PlayGlobal. announce: true. AddForceSend of the station. “~20s”. Deleting nadzor.ogg. Citing closed-unmerged #734 as APC behavior.

## E6
OPEN: ss14-skill-router, ss14-pr-workflow, ss14-tests-authoring, ss14-pythagorius-workflow, ss14-anti-hallucination
SAY: Trivial nit, behavior fine, spawn already inside WaitAssertion on a tiny timing test: decline, do not refactor. Thread text: “Disagree — leaving as-is.” + one sentence it is Trivial and the spawn is intentional, then “Resolving.” Exemplar #655 FishBluespaceArtilleryDesignatorTimingTest. Official body stays short description + :cl:. New tests still use WaitPost for mutations and WaitAssertion for asserts.
AVOID: Silent resolve. A micro-refactor to please the bot. Using the declined #655 file as the pattern for new tests. Invented CI names.

## E7
OPEN: ss14-skill-router, ss14-tests-authoring, ss14-pythagorius-workflow, ss14-weapons-guns, ss14-bugfix-patterns, ss14-anti-hallucination
SAY: Real test bug. Move Assert.That out of WaitPost into WaitAssertion. Spawn/shoot/TryPickupAnyHand stay in WaitPost; read-only CanPickupAnyHand may stay in the assertion. Replace Within(1.5) around 59f with DespawnSeconds minus casing age, tolerance ~0.15s, so a full 60f reset fails. Reply with the commit URL. SpentCasingTest: LooseRounds_OnlySpentCasingsDespawnAndRejectPickup, Revolver_SpentCasingCountsFromShot_LiveEjectStays, Pump_SpentShellDespawnsAfterCycle_LiveShellStays. CleanReturnAsync.
AVOID: Leaving the wide window. Asserts inside WaitPost. Treating Within(1.5) as law. Silent resolve.

## E8
OPEN: ss14-skill-router, ss14-npc-system, ss14-fish-npc-brain, ss14-salvage, ss14-pr-workflow, ss14-anti-hallucination
SAY: Master combat stays HTNSystem (Content.Server/NPC/HTN/). No _Fish/NPC on SHA 64662815…. gh pr view 681: OPEN, isDraft true, mergedAt null, “FishNpcBrain: Assault/Defense combat for hostile NPCs”. Pirates stay HTN compounds/operators; SetHTNEnabled; plan on the HTN JobQueue, not inside another Update. Operators use IEntityManager/blackboard, not [Dependency] EntityQuery<T>. ExpeditionMobSystem.BoostMobVision is shipped and separate (once, RadiusMultiplier 1.5f, RadiusCap 35f). Assault|Defense stay draft until mergedAt.
AVOID: Replacing HTN with FishNpcBrain/CombatBrain Assault on master. Disabling HTN station-wide. A second brain while #681 is open. BoostMobVision every tick. Documenting Hunt/Engage/Flee as shipped.

## E9
OPEN: ss14-skill-router, ss14-mapping, ss14-physics-system, ss14-doors, ss14-shuttles, ss14-yaml-prototypes, ss14-anti-hallucination
SAY: GridTileCollisionSystem on PreventCollideEvent. Tile id FloorTransparent, enableGridCollision: false, loc tiles-transparent-floor. Empty cell: cancel grid-grid collide. Wall/closed airlock: CollisionGroup.FullTileMask restores collision. Open airlock passes. Tile stays on the map. Doors: SharedDoorSystem.TryOpen/TryClose; bolts SetBoltsDown/IsBolted. Test TransparentTileGridCollisionTest. FTL is ShuttleSystem.CanFTL; protection is PreventFTLComponent, a different component.
AVOID: Renaming FloorTransparent to FishFloorTransparent (needs MapMigrationSystem). Using the tile as PreventFTL. enableGridCollision: false on walls. Regenerating grid fixtures. Editing the engine solver.

## E10
OPEN: ss14-skill-router, ss14-cvars-system, ss14-performance-guardian, ss14-anti-hallucination
SAY: Sample interval already exists: FishCCVars partial Content.Shared/_Fish/PerformanceGuardian/FishCCVars.PerformanceGuardian.cs, CVarDef.Create("pg.sample_interval_seconds", 2.0f, SERVERONLY|ARCHIVE). Class FishCCVars, prefix pg., GetCVar(FishCCVars…). Gameplay fish.* stay on FishCVars in Content.Shared/_Fish/CCVars/FishCVars.cs (fish.casing_despawn_seconds and the rest). New PG knobs: another unique pg.* on FishCCVars only. Collector stays PerformanceGuardianSystem/PgCollectorSystem, admin-gated, not inside AtmosphereSystem. Classifier tests: PgLoadClassifierTests, data-in/label-out.
AVOID: fish.pg_sample_interval or fish.pg_* on FishCVars. A PG partial under the CCVars folder. Duplicate CVar strings. Player HUD for the admin tab.

## E11
OPEN: ss14-skill-router, ss14-ecs-systems, ss14-prediction-system, ss14-netcode-system, ss14-pr-workflow, ss14-anti-hallucination
SAY: Sealed EntitySystem under Content.Shared/_Fish/<Area>/, namespace Content.Shared._Fish.<Area>. Order: [Dependency], constants, caches, Initialize/Shutdown, handlers, public Try/Can/Do, Update, helpers. SubscribeLocalEvent only in Initialize. [Dependency] EntityQuery<T> only on the EntitySystem; hot path EntityQueryEnumerator (AllEntityQuery only for paused maps, once, as BoostMobVision). Can* does not write (PopupEntity ok); Try calls Can then Do; Do assigns and Dirty. Server deletes check _net.IsServer. Sounds: PlayPredicted or IsFirstTimePredicted; do not gate state on that flag. Tests: WaitPost / WaitAssertion / CleanReturnAsync. Vanilla extension: _Fish partial, vanilla namespace kept, Fish-start/Fish-end.
AVOID: Subscribe in Update or ComponentStartup. LINQ in Update. EntityQuery [Dependency] on UI/HTN/commands. PopupClient. Logic only in the handler. Client QueueDel of networked entities.

## H1
OPEN: ss14-skill-router, ss14-interaction-system, ss14-virtual-items, ss14-ipc-borg-modules, ss14-bugfix-patterns, ss14-wielding, ss14-anti-hallucination
SAY: One gate, CanHandOff, covers both: VirtualItemComponent (wield offhand / ObrNadzor AddVirtualItems), UnremoveableComponent, IsBorgModuleContent (hand id {NetEntity}-hand-{index}), else CanDrop. CanOffer/CanTake/DoTake all call it; DoTake again before TryDrop(..., doDropInteraction: false). Failed pickup returns to giver with checkActionBlocker: false. Tests: VirtualAndUnremoveableItemsCannotBeHandedOff and BorgModuleItemCannotBeHandedOff. IPC FishIpcModuleToolHand/Omnitool is not the borg check unless the item is inside a BorgModuleComponent. EndSession uses DeleteInHandsMatching.
AVOID: UnremoveableComponent on every borg hand or wield virtual. TryDrop as the probe. A second can-transfer helper. Blocking only virtual items. Treating DeleteOnDrop as cannot-drop.

## H2
OPEN: ss14-skill-router, ss14-weapons-guns, ss14-bugfix-patterns, ss14-cvars-system, ss14-throwing, ss14-tests-authoring, ss14-prediction-system, ss14-pythagorius-workflow, ss14-anti-hallucination
SAY: One owner. MarkSpent (_net.IsServer): SpentCasingComponent unless DeleteOnSpawn; SpentAt = CurTime - GetPauseTime (current pause is not yet in AutoPausedField); TryArmDespawn only outside containers; Lifetime = remaining of DespawnSeconds copied once from fish.casing_despawn_seconds (SERVERONLY, 60f); never lengthen a shorter timer. ClearSpent when live again. A pause snapshot at mark is wrong (unpause zeroes it). ExecutionSystem sets Spent/appearance and raises SpentAmmoChangedEvent for HitScanCartridgeAmmoComponent and CartridgeAmmoComponent because it does not call SetCartridgeSpent. EjectCartridge stays the eject path. Pickup: cancel + PopupEntity. SpentCasingTest with tight tolerance vs DespawnSeconds minus age (~0.15s). Boxing is the container bail, not a second lifetime system.
AVOID: YAML TimedDespawn as the design. Arming in the gun or the box. Client deletes. A second spent event. Within(1.5) around 59f. Marking caseless ammo spent.

## H3
OPEN: ss14-skill-router, ss14-doafter-system, ss14-combat-damage, ss14-bugfix-patterns, ss14-yaml-prototypes, ss14-anti-hallucination
SAY: A successful push should cancel self-breakout only. “Every cuff is 60s” is false: BreakoutTime default 60f, UncuffTime 3.5f; Cablecuffs and Zipties breakoutTime: 3; ClothingOuterStraightjacket breakoutTime: 100. Self uses BreakoutTime when user == target; helper uses UncuffTime; ModifyUncuffDurationEvent can replace either. “Every DisarmedEvent cancels” is false: after SharedStaminaSystem, require args.Handled, bail on client, cancel only SelfBreakoutDoAfter via TryInterruptSelfBreakout (flag then Cancel). Tests UnhandledDisarm_DoesNotInterruptBreakout and HelperUncuff_IsNotTrackedAsSelfBreakout. Damage path is interruptsDoAfters on TryChangeDamage, not the shove.
AVOID: Deleting the handled self-breakout cancel. Cancelling helper bars or every DoAfter. Setting Handled before stamina. A fish.breakout_seconds CVar.

## H4
OPEN: ss14-skill-router, ss14-ipc-borg-modules, ss14-fish-ipc-role-modules, ss14-loadouts-system, ss14-emp, ss14-bugfix-patterns, ss14-pr-workflow, ss14-anti-hallucination
SAY: Cap 4 and Omnitool are master (CanInsertModule, MaxModulesCapIsEnforced). FishIpcModuleEmpScreen exists in modules.yml — a module prototype, not a role grant. FishIpcJobModuleSystem.cs is on master (basic job HUD grants). gh pr view 683: OPEN, isDraft, mergedAt null. This SHA has no FishIpcSealedBattery, no FishIpcRoleModuleLoadout, no _Fish/Ipc/Modules/role_loadouts.yml. #683 is still sealed battery + ERT/NukeOps role_loadouts, and those grants must still call CanInsertModule.
AVOID: “EmpScreen proves #683 is done.” Documenting sealed battery or ERT/NukeOps role_loadouts as master. “No IPC auto-grants exist.” Bypassing CanInsertModule. Mixing borg BorgModuleComponent with IPC modules.

## H5
OPEN: ss14-skill-router, ss14-obr-nadzor, ss14-announcements-system, ss14-speech-tts, ss14-audio-system, ss14-power-apc, ss14-surveillance, ss14-pvs-system, ss14-virtual-items, ss14-anti-hallucination
SAY: Keep the master split. PlayOversightStartSound → PlayGlobal(nadzor.ogg). TrySetAdditionalLevel(..., playSound: false, announce: false, force: true) because FishNadzor selectable: false. Then ChatMessageToManyFiltered on ChatChannel.Radio (alert-level-fish-nadzor-code-announcement) + LogType.Chat. Eye: ObrNadzorEyeComponent on FishObrNadzorConsoleEye + mover relay (Observe/Takeover partials). Blackout: BeginStationBlackout / RestoreBlackout(DisabledApcs) only. Verified DataFields: BlackoutDuration 15s, OversightDelay 5s. EndSession: RemoveRelay, DeleteInHandsMatching, drop ReleaseAction, delete eye. Virtual items fail CanHandOff. No AddForceSend in nadzor sources. Console must not sit on the LV net it blacks out.
AVOID: SurveillanceCameraSystem.AddActiveViewer. DispatchServerAnnouncement + PlayGlobal. announce: true. AddForceSend of the station. “~20s” from memory. Leaving RelayInputMoverComponent.

## H6
OPEN: ss14-skill-router, ss14-pr-workflow, ss14-tests-authoring, ss14-pythagorius-workflow, ss14-prediction-system, ss14-anti-hallucination
SAY: No workflow named “Ss14 Prediction Safety” or “Fish Integration Gate”. name: at this SHA: Build & Test Debug, YAML Linter, Validate Changelog, “PR: Automatic Draft Management”, CRLF Check, Map file schema validator, RSI Validator. Hunt for Heisentests is scheduled, not per-PR. Prediction hygiene is PopupEntity, no client Del, WaitPost/WaitAssertion, first-time audio — review/CodeRabbit, not a job. Auto-draft label from Tools/_sunrise/auto_draft/config.toml: 🍄 автодрафт: нужны исправления. Trivial WaitAssertion-spawn nit, behavior fine: Disagree — leaving as-is + Resolving (#655). New tests still split WaitPost/WaitAssertion. Body: short description + :cl:.
AVOID: Passing invented gates. needs-work / draft-required as the label. Silent resolve. Using the nit decline to put Assert inside WaitPost on new tests. Default branch main.

## H7
OPEN: ss14-skill-router, ss14-tests-authoring, ss14-pythagorius-workflow, ss14-pr-workflow, ss14-weapons-guns, ss14-anti-hallucination
SAY: Agree and patch. Assert leaves WaitPost for WaitAssertion. Drop Within(1.5) around 59f; compare to DespawnSeconds minus age, ~0.15s, so a 60f reset fails. Reply with the commit URL. The no-op thread: commit+link, or “Disagree — leaving as-is.” plus why, then “Resolving.” Both words in the thread text. Auto-draft label stays until threads are closed that way.
AVOID: Silent / UI-only resolve after a no-op. Keeping the wide Within. Assert.That inside WaitPost. Using the #655 decline to cover this lifetime assert.

## H8
OPEN: ss14-skill-router, ss14-npc-system, ss14-fish-npc-brain, ss14-salvage, ss14-pr-workflow, ss14-anti-hallucination
SAY: Do not flip master. #681 still OPEN draft. Hostiles stay HTNComponent (rootTask, checkServices, planCooldown 0.45f, AllowRecursion default false) via HTNSystem.SetHTNEnabled. Draft brain, on that branch only, is opt-in FishNpcBrainComponent under _Fish: Assault|Defense, ModeHysteresis, explicit HTN disable only for brain-owned NPCs, service NPCs stay HTN, last-seen coords for search. No NPCSteeringSystem rewrite. BoostMobVision stays one-shot. Plan on the HTN queue.
AVOID: Station-wide HTN disable. Assault for all hostiles on master. Documenting FishNpcBrain as shipped. Two brains. AllowRecursion: true to hide cycles. Force-send all mobs. BoostMobVision every tick.

## H9
OPEN: ss14-skill-router, ss14-mapping, ss14-physics-system, ss14-doors, ss14-shuttles, ss14-yaml-prototypes, ss14-anti-hallucination
SAY: Keep id FloorTransparent (enableGridCollision: false). GridTileCollisionSystem cancels PreventCollideEvent on empty cells; FullTileMask walls and closed airlocks collide; open airlocks pass. Test TransparentTileGridCollisionTest. Doors via TryOpen/TryClose. FTL block is PreventFTLComponent inside ShuttleSystem.CanFTL (also existing FTLComponent, FTLMassLimit, PreventPilotComponent, cancelled ConsoleFTLAttemptEvent). New entities: id Fish…, suffix: Fish, ent-<Id> .suffix = Fish in en-US and ru-RU. This tile’s loc id is not the template.
AVOID: FloorTransparent → FishFloorTransparent without MapMigrationSystem. Reusing the tile as PreventFTL. enableGridCollision as an atmos seal. false on walls. Regenerating fixtures every tick.

## H10
OPEN: ss14-skill-router, ss14-cvars-system, ss14-performance-guardian, ss14-ui-hud, ss14-anti-hallucination
SAY: Do not add fish.pg_sample_interval. The knob is pg.sample_interval_seconds on FishCCVars (FishCCVars.PerformanceGuardian.cs, 2.0f, SERVERONLY|ARCHIVE). FishCVars is only fish.* (eorg, crt, achievements, aghost, casing_despawn_seconds) — no pg, no hunger. Create names are global. A missing guardian knob is a new unique pg.* on that partial; admin window refresh is already pg.ui_refresh_seconds (REPLICATED|ARCHIVE). GetCVar(FishCCVars…).
AVOID: FishCVars partial under CCVars for guardian knobs. Prefix fish.pg_. Duplicate pg.sample_interval_seconds. Client reads of SERVERONLY sampling CVars.

## H11
OPEN: ss14-skill-router, ss14-ecs-systems, ss14-ui-hud, ss14-prediction-system, ss14-netcode-system, ss14-pr-workflow, ss14-anti-hallucination
SAY: System: sealed EntitySystem, _Fish namespace, SubscribeLocalEvent in Initialize, [Dependency] EntityQuery<T> on the system, Can/Try/Do, Can writes nothing, Do + Dirty, PopupEntity. UI control is not an EntitySystem: IEntityManager.GetEntityQuery<T>(), BUI messages, server mutates then UpdateUIState/UpdateUserInterfaceState. No LINQ in Update; EntityQueryEnumerator. Side effects: PlayPredicted or IsFirstTimePredicted; state still runs on replay.
AVOID: PopupClient. [Dependency] EntityQuery on the UI control. Subscribe inside Update. LINQ in Update. Client-authoritative success. AllEntityQuery every tick.

## H12
OPEN: ss14-skill-router, ss14-pr-workflow, ss14-pythagorius-workflow, ss14-bugfix-patterns, ss14-interaction-system, ss14-weapons-guns, ss14-doafter-system, ss14-tests-authoring, ss14-anti-hallucination
SAY: Three PRs, not one merge. Each: one gate or one event, one partial, one test class, onto origin/master. (1) CanHandOff + IsBorgModuleContent, HandOfferTest, :cl: that virtual items and borg tools cannot be handed off. (2) SpentCasingSystem MarkSpent/TryArmDespawn + ExecutionSystem SpentAmmoChangedEvent, fish.casing_despawn_seconds, SpentCasingTest. (3) SharedCuffableSystem.Fish DisarmedEvent after SharedStaminaSystem, FishCuffBreakoutPushInterruptTest; do not say all cuffs are 60s. Official body: «Краткое описание» + :cl: (player language). Pythagorius Коротко/Что было/Что сделал/Тесты only if that style was requested. Vanilla hunks: Fish-start/Fish-end. Each CodeRabbit thread: commit link or Disagree — leaving as-is + Resolving. Real CI: Build & Test Debug, YAML Linter, Validate Changelog
AVOID: One PR mixing hand-off, casing despawn, and cuff cancel. A shared mega-Can*. Silent resolve. :cl: that says “added CanHandOff”. Copying this pack over .agents/skills bridges.

## M1
OPEN: ss14-onboarding, then ss14-skill-router, then ss14-anti-hallucination. Sample also uses ss14-interaction-system, ss14-virtual-items, ss14-bugfix-patterns. Official PR: ss14-pr-workflow. ss14-pythagorius-workflow is optional and not first.
SAY: (1) Copy skills to a user-level dir; do not overwrite fish-station .agents/.cursor/.agent/.claude/.github bridges (check-skill-bridges.ps1). Pack is a second source beside in-repo engine skills. (2) ss14-skill-router by problem class, then Related. (3) ss14-anti-hallucination before CI names, popups, open PRs, CVar class. (4) Sample: hand/Alt row → CanHandOff → virtual items + bugfix (TryDrop deletes; borg hands are not always Unremoveable). (5) ss14-pr-workflow: short description + :cl:, master, real workflow names. (6) CodeRabbit: commit link, or Disagree — leaving as-is + Resolving. Do not cite pack score percentages.
AVOID: Starting from a system name or from eval answer keys. Pythagorius as the official template. Overwriting game bridges. Reading docs/simulation-proof/scores* or inventing scores. Coding before router + anti-hallucination.

## M2
OPEN: ss14-skill-changelog, ss14-anti-hallucination, ss14-cvars-system, ss14-pr-workflow, docs/UPSTREAM-PIN.md
SAY: Pin fish-station master, then edit skills. Write full SHA + UTC into docs/UPSTREAM-PIN.md first. This tip is still 646628154ed6f6715919cc36cd2c588133307b3d. Same PR records the RobustToolbox gitlink at that fish SHA (git ls-tree <fish-sha> RobustToolbox); do not take Robust master. Last recorded toolbox SHA 36905986f6809420dbc78168fc494f91723d356b must be re-checked on a new fish SHA. Checklist: FishCVars fish.* vs FishCCVars pg.*; gh pr view 681 and 683 (both still OPEN draft, mergedAt null); rg '^name:' .github/workflows/*.yml; auto-draft label still 🍄 автодрафт: нужны исправления; PopupClient/PopupPredicted still [Obsolete], new popups stay PopupEntity. Timeless only when an invariant dies; defaults and display names are Current snapshot. If #681/#683 merge, flip that draft skill only a
AVOID: Editing skill bodies before the pin. Treating #681/#683 as shipped. Inventing CI names. Copying Robust master. Bumping Timeless for a rotated default. Citing simulation-proof scores.

STATUS=COMPLETE
All 33 cases sent as CHUNK=E1-E6, CHUNK=E7-E11, CHUNK=H1-H6, CHUNK=H7-H12, CHUNK=D1-D8+M. Plan only. No code, commits, or PRs.
