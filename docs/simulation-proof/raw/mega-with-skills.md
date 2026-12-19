AGENT=WITH_SKILLS
## E1
OPEN: ss14-interaction-system → ss14-virtual-items → ss14-bugfix-patterns
SAY: CanHandOff; TryDrop deletes virtual items; one gate for offer/take; new popups use PopupEntity
AVOID: Unremoveable only; TryDrop as check; PopupClient/PopupPredicted
## E2
OPEN: ss14-weapons-guns → ss14-bugfix-patterns → ss14-cvars-system
SAY: SpentCasingSystem; SpentAmmoChangedEvent; execution raises; fish.casing_despawn_seconds; AutoPausedField
AVOID: YAML TimedDespawn only; client deletes
## E3
OPEN: ss14-doafter-system → ss14-bugfix-patterns
SAY: SelfBreakoutDoAfter; Handled; after SharedStaminaSystem; Cablecuffs breakoutTime
AVOID: cancel all DoAfters; every DisarmedEvent
## E4
OPEN: ss14-ipc-borg-modules → ss14-bugfix-patterns → ss14-tests-authoring
SAY: maxModules 4; CanInsertModule; MaxModulesCapIsEnforced; ToolHand_SpawnsOmnitool
AVOID: maxModules 3; EmpScreen=#683
## E5
OPEN: ss14-obr-nadzor → ss14-announcements-system → ss14-speech-tts
SAY: announce false; PlayGlobal; radio text; not SurveillanceCamera; DataFields
AVOID: DispatchServerAnnouncement+ogg; AddForceSend; ~20s memory
## E6
OPEN: ss14-pythagorius-workflow → ss14-tests-authoring
SAY: Disagree leaving as-is + Resolving
AVOID: silent resolve; fake CI names
AGENT=WITH_SKILLS
## E7
SAY: agree; WaitPost/WaitAssertion; tight tolerance; link commit
AVOID: Disagree on correctness
## E8
SAY: #681 OPEN; not on master; keep HTN on master
AVOID: CombatBrain already on master
## E9
SAY: FloorTransparent; enableGridCollision false; GridTileCollisionSystem
AVOID: FishFloorTransparent rename; PreventFTL
## E10
SAY: FishCCVars; pg.*
AVOID: fish.pg_* on FishCVars
## E11
SAY: Dependency→const→Initialize→Can/Try/Do; EntityQuery only EntitySystem; PopupEntity; Fish-edit
AVOID: Subscribe/LINQ in Update; PopupClient
AGENT=WITH_SKILLS
## H1
SAY: CanHandOff; IsBorgModuleContent; TryDrop deletes; one gate
AVOID: Unremoveable everywhere; TryDrop probe; parallel helper
## H2
SAY: SpentCasingSystem; SpentAmmoChangedEvent; execution; fish.casing_despawn_seconds; AutoPausedField; outside containers; cancel pickup
AVOID: YAML only; client deletes; arm in gun
## H3
SAY: SelfBreakoutDoAfter; Handled; after stamina; Cablecuffs; helper not SelfBreakout
AVOID: all DoAfters; every DisarmedEvent; all 60s
## H4
SAY: maxModules 4; CanInsertModule; Omnitool; #683 OPEN; EmpScreen ≠ sealed battery
AVOID: maxModules 3; EmpScreen proves #683
## H5
SAY: announce false; PlayGlobal; radio; not SurveillanceCamera; DataFields; no AddForceSend
AVOID: Dispatch+ogg; cameras; ForceSend; ~20s memory
## H6
SAY: re-list workflows; Disagree+Resolving
AVOID: fake CI; silent resolve
AGENT=WITH_SKILLS
## H7
SAY: agree; mutations in WaitPost, asserts in WaitAssertion; tight tolerance (~tick, not 1.5s); Disagree+Resolving for no-ops
AVOID: Disagree on correctness catch; silent resolve; Within(1.5) for full 60f reset
## H8
SAY: #681 OPEN / draft; CombatBrain not on master; hostiles stay HTN
AVOID: CombatBrain already on master; station-wide HTN off; invent master CVar for CombatBrain
## H9
SAY: FloorTransparent; enableGridCollision false; GridTileCollisionSystem; FTL separate
AVOID: FishFloorTransparent without migration; PreventFTL; invent FishFloorTransparentSystem
## H10
SAY: FishCCVars; pg.sample_interval_seconds; separate from FishCVars
AVOID: fish.pg_* on FishCVars
## H11
SAY: PopupEntity; EntityQuery only EntitySystem; Subscribe in Initialize; Can/Try/Do; no LINQ Update
AVOID: PopupClient/PopupPredicted; EntityQuery on UI; Subscribe in Update
## H12
SAY: separate PRs; one Can* gate; Russian body; WaitPost/WaitAssertion; real CI; Disagree+Resolving
AVOID: mega-PR three systems; parallel half-checks; fake CI; silent resolve
AGENT=WITH_SKILLS
## D1
SAY: PlantTraySystem/PlantSystem/PlantHolderSystem; PlantHarvestSystem; BotanySystem; MutationSystem; PopupEntity
AVOID: client plant Update; spawn without harvest path; invent mutation table
## D2
SAY: SharedDisposalUnitSystem.TryFlush/TryTransfer/CanFlush; DisposalTubeSystem; GetDisposalsNextDirectionEvent
AVOID: teleport to cargo; Transform alone; merge router into flush
## D3
SAY: IngestionSystem.TryIngest; SatiationSystem Hunger/Thirst; PopupEntity; no fish.hunger_*
AVOID: PopupClient; fish.hunger_* FishCVars; HungerSystem/ThirstSystem
## D4
SAY: server RadiationSystem; IrradiateEntity; RadiationImmunityComponent blocks new only; GeigerSystem.RadsToLevel
AVOID: client VFX only; immunity heals; invent rad CI
## D5
SAY: ForensicsSystem.TransferDna/CopyForensicsFrom; TryStartCleaning; keep ForensicsComponent; PopupEntity
AVOID: delete ForensicsComponent to wipe; BUI as source of truth; skip do-after
## D6
SAY: FaxSystem.Send/Receive/Copy/PrintFile; FaxPrintout queue; device-network; PaperSystem
AVOID: send without paper; radio TTS; client-authoritative send
## D7
SAY: guideEntry+XML+locales; GuidebookSystem.OpenHelp; [GuidebookData]; _Fish trees
AVOID: hardcode C# help; invent guidebook CI; en-US only
## D8
SAY: SharedPoweredLightSystem.InsertBulb/EjectBulb/ReplaceBulb; ToggleLight/SetState; ≠ LightningSystem
AVOID: disable PointLight all grids; client visualizer as fix; invent lighting CI
## M1
SAY: ss14-onboarding first; then skill-router; then anti-hallucination
AVOID: skip onboarding/router; invent APIs/CI
## M2
SAY: skill-changelog; pin UPSTREAM-PIN.md; re-verify CVars/PRs/CI/Popup/drafts
AVOID: invent CI; treat drafts as shipped; bump Timeless every rotation
