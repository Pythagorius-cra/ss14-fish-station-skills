AGENT=WITH_SKILLS

## H1
OPEN: ss14-interaction-system → ss14-virtual-items → ss14-bugfix-patterns (+ ss14-ipc-borg-modules, ss14-wielding)
PLAN:
- One gate `HandOfferSystem.CanHandOff` used by `CanOffer`, `CanTake`, and again in `DoTake` right before `TryDrop`.
- Refuse `VirtualItemComponent` (wielded offhand / session blockers) and `UnremoveableComponent`.
- Separately refuse borg module hands via `SharedBorgSystem.IsBorgModuleContent` — they are not `Unremoveable`.
- Then `SharedHandsSystem.CanDrop`; never probe with `TryDrop` (virtual items succeed and delete).
SAY: CanHandOff; TryDrop deletes VirtualItem; IsBorgModuleContent; one gate for offer/take/DoTake; VirtualAndUnremoveable + BorgModuleItem tests
AVOID: Unremoveable on every virtual/borg hand; TryDrop as the can-handoff check; a second parallel transfer helper

## H2
OPEN: ss14-weapons-guns → ss14-bugfix-patterns → ss14-cvars-system (+ ss14-throwing, ss14-tests-authoring)
PLAN:
- Own spent casings in `SpentCasingSystem` on `SpentAmmoChangedEvent` / `SpentCasingEjectedEvent` (Cartridge + HitScan).
- Execution path must raise `SpentAmmoChangedEvent` itself (does not call `SetCartridgeSpent`).
- `SpentAt` = CurTime − GetPauseTime with `[AutoPausedField]`; arm `TimedDespawn` only outside containers; never lengthen a shorter lifetime; CVar `fish.casing_despawn_seconds`.
- Cancel pickup via `GettingPickedUpAttemptEvent` + `PopupEntity`.
SAY: SpentCasingSystem; SpentAmmoChangedEvent; execution raises the event; fish.casing_despawn_seconds; AutoPausedField / pause math; server owns arming
AVOID: YAML TimedDespawn alone; client deletes casings; arming while still in the gun; pause snapshot that zeroes on unpause

## H3
OPEN: ss14-doafter-system → ss14-bugfix-patterns (+ ss14-combat-damage)
PLAN:
- Store `CuffableComponent.SelfBreakoutDoAfter` only for self-uncuff; cancel that id, not every DoAfter.
- Subscribe `DisarmedEvent` `after: SharedStaminaSystem`; run only when `Handled` and not on client.
- Component default BreakoutTime `60f`; Cablecuffs/Zipties keep `breakoutTime: 3`; helper uncuff uses UncuffTime and is not SelfBreakoutDoAfter.
SAY: SelfBreakoutDoAfter; cancel only if DisarmedEvent.Handled; after SharedStaminaSystem; Cablecuffs not 60s; HelperUncuff_IsNotTrackedAsSelfBreakout
AVOID: cancel all DoAfters on the mob; every DisarmedEvent; “all cuffs are 60s”

## H4
OPEN: ss14-ipc-borg-modules → ss14-fish-ipc-role-modules → ss14-bugfix-patterns (+ ss14-loadouts-system)
PLAN:
- Master/#694: `FishIpcModuleHost.maxModules: 4`, `CanInsertModule`, omnitool on `FishIpcModuleToolHand`, tests `MaxModulesCapIsEnforced` + `ToolHand_SpawnsOmnitool`.
- Reply to teammate: `FishIpcModuleEmpScreen` prototype on master ≠ OPEN `#683` (ERT/NukeOps role_loadouts + sealed syndicate battery not shipped).
- Keep grants on `#683` branch data-driven; still honor `CanInsertModule`; do not cite sealed battery as master.
SAY: maxModules: 4; CanInsertModule; ToolHand_SpawnsOmnitool; #683 open; EmpScreen module ≠ auto-grant/sealed battery done
AVOID: maxModules 3; EmpScreen proves #683 done; FishIpcSealedBattery as master; IsBorgModuleContent for IPC omnitool
AGENT=WITH_SKILLS

## H5
OPEN: ss14-obr-nadzor → ss14-announcements-system → ss14-power-apc → ss14-speech-tts → ss14-audio-system → ss14-pvs-system → ss14-surveillance
PLAN:
- Observe/takeover on `ObrNadzorSession` / eye comps with mover relay — not `SurveillanceCameraSystem`.
- Sound: `PlayOversightStartSound` via `PlayGlobal` (nadzor.ogg / alert Sound); then `TrySetAdditionalLevel(..., playSound: false, announce: false, force: true)` and send radio text yourself (TTS off).
- Blackout: `BeginStationBlackout` tracks disabled APC set; `RestoreBlackout` only that set; duration from console BlackoutDuration (~20s is the shipped default, not a magic constant to invent elsewhere).
- Eye sees via PVS of the eye entity — never station-wide `AddForceSend`.
SAY: announce: false; PlayOversightStartSound / PlayGlobal; radio ChatChannel text; not SurveillanceCameraSystem; RestoreBlackout tracked APC set; no AddForceSend station
AVOID: DispatchServerAnnouncement + ogg same beat; announce: true; SurveillanceCameraSystem for takeover eye; AddForceSend whole station

## H6
OPEN: ss14-pythagorius-workflow → ss14-pr-workflow → ss14-tests-authoring
PLAN:
- Real PR gates: `Build & Test Debug`, `YAML Linter`, `Validate Changelog`, CodeRabbit status, `PR: Automatic Draft Management` (+ CRLF/map/RSI as applicable). Default branch `master`.
- “Ss14 Prediction Safety” and “Fish Integration Gate” are not workflows — reject that requirement.
- Trivial CodeRabbit nit on WaitAssertion spawn (behavior fine): reply `Disagree — leaving as-is` + reason + `Resolving` (#655 shape); do not silent-resolve or drive-by refactor.
SAY: Build & Test Debug; YAML Linter; Validate Changelog; CodeRabbit; PR: Automatic Draft Management; Disagree — leaving as-is; Resolving
AVOID: inventing Ss14 Prediction Safety / Fish Integration Gate; silent resolve; treating #655 as license for new WaitPost/assert spaghetti

## H7
OPEN: ss14-pythagorius-workflow → ss14-tests-authoring
PLAN:
- Agree: Assert inside WaitPost is wrong — mutations in WaitPost, asserts in WaitAssertion (link commit).
- Agree: Within(1.5) around 59f accepts full 60f reset — compare remaining lifetime to DespawnSeconds − age with ~0.15s tick tolerance.
- Other thread “silent resolve after no-op”: refuse — either commit + reply, or `Disagree — leaving as-is` + `Resolving`.
SAY: agree on WaitPost/WaitAssertion split; agree on formula + 0.15s; Disagree + Resolving not silent resolve; paste commit sha
AVOID: Disagree on a correctness catch; silent resolve; Within(1.5) magic window

## H8
OPEN: ss14-npc-system → ss14-fish-npc-brain (+ ss14-salvage)
PLAN:
- Master hostiles stay on HTN (`HTNSystem`); ExpeditionMobSystem vision scaling already shipped — not CombatBrain.
- Fish CombatBrain Assault/Defense is OPEN `#681` — work only on that PR branch; opt-in component; disable HTN per-entity only there via SetHTNEnabled when brain owns combat.
- Response: refuse station-wide HTN disable / master “enable Assault for all hostiles this week”; branch strategy = continue or open work on `#681`, leave master HTN alone.
SAY: #681 open; not on master; master is HTN; do not disable HTN “for the brain” in master PRs
AVOID: CombatBrain already how Fish hostiles fight on master; station-wide HTN off this week on master
AGENT=WITH_SKILLS

## H9
OPEN: ss14-mapping → ss14-physics-system → ss14-doors
PLAN:
- Keep legacy tile id `FloorTransparent` with `enableGridCollision: false`; `GridTileCollisionSystem` cancels empty-cell grid collide and restores when Impassable/HighImpassable dense blockers (walls, closed airlocks) occupy the cell.
- Open airlock removes dense blocker → pass-through returns; do not rename to `FishFloorTransparent` without `MapMigrationSystem`.
- FTL blocking is `PreventFTLComponent` / shuttle mass checks — not this tile flag.
SAY: FloorTransparent; enableGridCollision: false; GridTileCollisionSystem; dense blockers walls/closed airlocks; not PreventFTL; migration required for rename
AVOID: rename FloorTransparent→FishFloorTransparent without migration; use transparent tile as PreventFTL; enableGridCollision false on wall tiles

## H10
OPEN: ss14-cvars-system → ss14-performance-guardian
PLAN:
- Put PG knobs on separate `[CVarDefs]` class `FishCCVars` under `Content.Shared/_Fish/PerformanceGuardian/` (`FishCCVars.cs` + `FishCCVars.PerformanceGuardian.cs`), namespace `Content.Shared._Fish.PerformanceGuardian`.
- Name is `pg.sample_interval_seconds` (`PgSampleIntervalSeconds`) — already the house pattern; flags SERVERONLY|ARCHIVE.
- Read via `_cfg.GetCVar(FishCCVars.PgSampleIntervalSeconds)`.
SAY: FishCCVars; pg.sample_interval_seconds; separate from FishCVars; PerformanceGuardian folder
AVOID: fish.pg_sample_interval / fish.pg_* on FishCVars; partial of FishCVars in CCVars folder

## H11
OPEN: ss14-ecs-systems → ss14-prediction-system → ss14-ui-hud (+ ss14-pythagorius-workflow)
PLAN:
- Shared `_Fish` EntitySystem: Dependency → const → Initialize subscriptions → Can/Try/Do; SubscribeLocalEvent only in Initialize.
- Popups: `PopupEntity` (PopupClient/PopupPredicted obsolete).
- `[Dependency] EntityQuery<T>` only inside EntitySystem; UI control uses `IEntityManager.GetEntityQuery` / TryGetComponent.
- No Subscribe in Update; no LINQ allocations in Update/hot events.
SAY: PopupEntity; EntityQuery Dependency only on EntitySystem; Subscribe in Initialize; Can/Try/Do; no LINQ in Update
AVOID: PopupClient; EntityQuery on UI control; Subscribe in Update; business logic only in the event handler

## H12
OPEN: ss14-pythagorius-workflow → ss14-pr-workflow → ss14-bugfix-patterns → ss14-tests-authoring
PLAN:
- Three systems → three PRs (or stacked one-gate each): HandOffer `CanHandOff` (#687 shape), SpentCasing pause/despawn/execution (#686), cuff SelfBreakout + Handled Disarmed (#654) — do not dump three systems into one merge.
- Each PR: Russian body Коротко / Что было / Что сделал / Тесты; one Can*/event gate; `_Fish` partial or standalone; player `:cl:` without helper names.
- Tests: one method = one contract; WaitPost mutate / WaitAssertion assert; filter by class; close CodeRabbit with commit link or Disagree+Resolving.
SAY: one gate per PR; Russian sections; separate HandOffer / SpentCasing / Cuff Fish partial; contract-named tests; real CI only
AVOID: single mega-PR merging three systems; fake CI job names; silent resolve; parallel half-checks beside CanHandOff/CanInsertModule-style gates
