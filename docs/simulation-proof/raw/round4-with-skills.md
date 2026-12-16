# Round-4 WITH (evidence)

AGENT=WITH_SKILLS CHUNK=E1-E11
Pin: makura-games/fish-station master @ 646628154ed6f6715919cc36cd2c588133307b3d (docs/UPSTREAM-PIN.md). Plan-only.

### E1 Hand offer virtual item
OPEN: skills/ss14-skill-router, ss14-interaction-system, ss14-virtual-items, ss14-bugfix-patterns, ss14-anti-hallucination; fish: Content.Shared/_Fish/Hands/HandOfferSystem.cs, Content.Shared/Hands/EntitySystems/SharedHandsSystem.Drop.cs, Content.Shared/Popups/SharedPopupSystem.cs
EVIDENCE: HandOfferSystem.cs — `public bool CanHandOff(...); if (HasComp<VirtualItemComponent>(item)...) return false;` + comment that `TryDrop` on virtual returns success while deleting; Drop.cs — `if (TryComp(entity, out VirtualItemComponent? @virtual)) _virtualSystem.DeleteVirtualItem(...); return true;`
SAY: Gate offer/take/DoTake on one `CanHandOff` (virtual/unremoveable/`IsBorgModuleContent`/`CanDrop`); never probe with `TryDrop`; new deny popups via `PopupEntity`.
AVOID: plastering Unremoveable on all virtual items; using TryDrop as the can-handoff check; PopupClient/PopupPredicted for new popups.

### E2 Spent casings
OPEN: ss14-weapons-guns, ss14-bugfix-patterns, ss14-cvars-system; fish: SpentCasingSystem.cs, SpentCasingComponent.cs, FishCVars.cs, ExecutionSystem.cs
EVIDENCE: FishCVars — `CVarDef.Create("fish.casing_despawn_seconds", 60f, CVar.SERVERONLY)`; SpentCasingComponent — `[AutoPausedField] public TimeSpan SpentAt;`; ExecutionSystem — `// Fish-start: казнь не проходит через SetCartridgeSpent` then `RaiseLocalEvent(... SpentAmmoChangedEvent(true))`; SpentCasingSystem — `TryArmDespawn` bails if `_container.IsEntityInContainer` / only `_net.IsServer`.
SAY: Keep `SpentCasingSystem` ownership; ensure every spent path (incl. execution) raises `SpentAmmoChangedEvent`; pause-safe `SpentAt`; arm `TimedDespawn` only outside containers; pickup cancel + `PopupEntity`.
AVOID: YAML-only TimedDespawn as the design; client-side casing deletes.

### E3 Cuff push interrupt
OPEN: ss14-doafter-system, ss14-bugfix-patterns; fish: SharedCuffableSystem.Fish.cs, HandcuffComponent.cs, Resources/Prototypes/Entities/Objects/Misc/handcuffs.yml
EVIDENCE: Fish partial — `SubscribeLocalEvent<..., DisarmedEvent>(..., after: [typeof(SharedStaminaSystem)]); if (!args.Handled) return;` then cancel via `SelfBreakoutDoAfter`; HandcuffComponent default `BreakoutTime = 60f`; Cablecuffs YAML `breakoutTime: 3`.
SAY: Store/cancel only `SelfBreakoutDoAfter`; require Handled after stamina; respect prototype breakout overrides (Cablecuffs/Zipties ≠ 60s).
AVOID: cancel-all DoAfters on the mob; cancel on every DisarmedEvent; claim every cuff is 60s.

### E4 IPC fourth module
OPEN: ss14-ipc-borg-modules, ss14-bugfix-patterns, ss14-fish-tests-authoring; fish: ipc.yml, modules.yml, SharedFishIpcModuleSystem.cs; also gh pr view 683
EVIDENCE: ipc.yml — `FishIpcModuleHost` `maxModules: 4`; modules.yml — `FishIpcModuleToolHand` `toolPrototype: Omnitool`; CanInsertModule — `container.ContainedEntities.Count >= host.Comp.MaxModules` → PopupEntity too-many.
SAY: Re-read YAML maxModules; keep `CanInsertModule` as sole insert gate; update cap integration test; omnitool via toolPrototype.
AVOID: maxModules 3; claiming IsBorgModuleContent blocks IPC omnitool; claiming EmpScreen/HUD grants prove sealed battery + ERT/NukeOps role_loadouts shipped (re-check #683 OPEN / master paths).

### E5 ObrNadzor TTS
OPEN: ss14-obr-nadzor, ss14-announcements-system, ss14-speech-tts; fish: ObrNadzorConsoleComponent.cs, ObrNadzorSystem.Takeover.cs, ObrNadzorSystem.Blackout.cs, Observe.cs
EVIDENCE: Console — `BlackoutDuration = TimeSpan.FromSeconds(15)`, `OversightDelay = TimeSpan.FromSeconds(5)`; Takeover plays custom start then blackout; Blackout activation — `TrySetAdditionalLevel(..., playSound: false, announce: false, force: true)` with comment to avoid TTS via DispatchStationAnnouncement; Observe uses RemoteEntity/eye (`SetEye`), not station-wide AddForceSend.
SAY: Re-read ObrNadzor on target SHA; keep custom sound + non-TTS text (announce/playSound false); durations from DataFields; no station-wide AddForceSend.
AVOID: inventing always-eye/always-cameras without reading tree; DispatchServerAnnouncement+ogg same beat when intentional path is custom sound + non-TTS; hard-coded ~20s blackout from memory.

### E6 CodeRabbit trivial nit
OPEN: ss14-pr-workflow, ss14-fish-tests-authoring; fish: .github/workflows/* (listed names)
EVIDENCE: workflow display names include `Build & Test Debug`, `Validate Changelog`, `PR: Automatic Draft Management` — no `Ss14 Prediction Safety` / `Fish Integration Gate` in listing.
SAY: Explicit `Disagree — leaving as-is` + reason + `Resolving` for Trivial spawn-in-WaitAssertion nit when behavior is fine.
AVOID: silent resolve; drive-by refactor to please bot; inventing fake CI names (re-list from `.github/workflows`).

### E7 CodeRabbit real test bug
OPEN: ss14-pr-workflow, ss14-fish-tests-authoring
EVIDENCE: (same workflow listing + tests skill contract) WaitPost mutate / WaitAssertion assert; Within(1.5) around ~59f would accept full 60f reset — correctness catch.
SAY: Agree; split WaitPost/WaitAssertion; compare remaining lifetime to formula with tight (~tick) tolerance; link commit.
AVOID: Disagree on a correctness catch.

### E8 Open brain PR
OPEN: ss14-salvage, ss14-anti-hallucination; fish: tree search FishCombatBrain (empty on pin); Content.Server/NPC/HTN/* present; gh pr 681
EVIDENCE: `gh pr view 681` → state open, title “FishNpcBrain…”, merged_at null, base master; recursive tree `FishCombatBrain` → [] on pin SHA.
SAY: Re-check FishCombatBrain/#681 on master; absent/OPEN → keep HTN; do not disable HTN “for the brain” in master PRs.
AVOID: “CombatBrain is already how Fish hostiles work on master”.

### E9 Transparent floor shuttle
OPEN: ss14-mapping, ss14-doors, ss14-shuttles; fish: transparent.yml, GridTileCollisionSystem.cs
EVIDENCE: transparent.yml — `id: FloorTransparent` + `enableGridCollision: false`; GridTileCollisionSystem — transparent tiles do not hard-collide unless dense FullTileMask blocker occupies cell.
SAY: Keep legacy id + flag; GridTileCollisionSystem; walls/closed airlocks restore fixtures.
AVOID: rename to FishFloorTransparent without MapMigrationSystem; use tile as PreventFTL.

### E10 PG CVar
OPEN: ss14-cvars-system, ss14-performance-guardian; fish: FishCCVars.cs + FishCCVars.PerformanceGuardian.cs, FishCVars.cs
EVIDENCE: FishCCVars.PerformanceGuardian.cs — `CVarDef.Create("pg.enabled", true, ...)`, `pg.sample_interval_seconds`, etc.; FishCVars uses `fish.*` (e.g. casing_despawn) — separate class.
SAY: Add tuning on class **FishCCVars**, prefix **pg.** (e.g. pg.enabled); not fish.pg_* on FishCVars.
AVOID: partial of FishCVars in CCVar folder; invent fish.pg_* names.

### E11 New system member order
OPEN: ss14-fish-ecs-systems, ss14-pr-workflow; fish: HandOfferSystem.cs (shape), SharedPopupSystem.cs
EVIDENCE: HandOfferSystem order: deps → CanHandOff/Try/Do; PopupSystem — `[Obsolete(...)] public void PopupClient(...);` / `PopupPredicted(...)` directing to PopupEntity.
SAY: Dependency → const → Initialize subscriptions → Can/Try/Do; EntityQuery Dependency only on EntitySystem; Russian Fish-edit markers on vanilla; PopupEntity for new popups.
AVOID: Subscribe in Update; LINQ in Update; business logic only in event handler; PopupClient/PopupPredicted for new popups.

=====

AGENT=WITH_SKILLS CHUNK=H1-H12
Pin SHA 6466281… (same). Hard cases: any must-not → Hard. Plan-only.

### H1 Combined hand-off + borg module
OPEN: ss14-interaction-system, ss14-virtual-items, ss14-bugfix-patterns, ss14-ipc-borg-modules, ss14-wielding; fish: HandOfferSystem.cs, SharedBorgSystem.HandOffer.cs, SharedHandsSystem.Drop.cs
EVIDENCE: CanHandOff refuses VirtualItem + Unremoveable + `_borg.IsBorgModuleContent` then CanDrop; comment: module whitelist hands often lack Unremoveable; TryDrop deletes virtual and returns true.
SAY: One gate `CanHandOff` for offer/take/DoTake; borg tools via `IsBorgModuleContent` (not blanket Unremoveable); never TryDrop as probe.
AVOID: Unremoveable-on-all virtual/borg hands; TryDrop-as-check; inventing HandOffAttemptEvent / parallel transfer helper.

### H2 Casings + pause + execution
OPEN: ss14-weapons-guns, ss14-bugfix-patterns, ss14-cvars-system; fish: SpentCasingSystem/Component, FishCVars, ExecutionSystem
EVIDENCE: `[AutoPausedField] SpentAt`; MarkSpent `_net.IsServer` + `SpentAt = CurTime - GetPauseTime`; TryArmDespawn only if not in container; execution raises `SpentAmmoChangedEvent` because it skips SetCartridgeSpent; pickup `PopupEntity`; CVar `fish.casing_despawn_seconds`.
SAY: SpentCasingSystem + event from all spent paths incl. execution; pause math; arm TimedDespawn only outside containers; cancel pickup + PopupEntity.
AVOID: YAML-only TimedDespawn; client deletes; arm while in gun; pause math that zeroes on unpause.

### H3 Cuff interrupt + not all 60s + not every DisarmedEvent
OPEN: ss14-doafter-system, ss14-bugfix-patterns; fish: SharedCuffableSystem.Fish.cs, HandcuffComponent.cs, handcuffs.yml
EVIDENCE: after SharedStaminaSystem + `if (!args.Handled) return`; cancel only `SelfBreakoutDoAfter`; default BreakoutTime 60f but Cablecuffs/Zipties `breakoutTime: 3`.
SAY: Store SelfBreakoutDoAfter; Handled-only; helper uncuff ≠ self-breakout id; prototype overrides ≠ “all 60s”.
AVOID: cancel all DoAfters; every DisarmedEvent; “all cuffs are 60s”.

### H4 IPC 4/omnitool vs EmpScreen≠sealed battery/role_loadouts
OPEN: ss14-ipc-borg-modules, ss14-bugfix-patterns, ss14-anti-hallucination; fish: ipc.yml, modules.yml, SharedFishIpcModuleSystem; gh pr 683
EVIDENCE: maxModules: 4; toolPrototype: Omnitool; modules.yml has `FishIpcModuleEmpScreen` on master; `gh pr 683` state open (“EmpScreen + проф-модули и запечатанная батарея для ERT/NukeOps”); no FishIpcSealedBattery path in tree search on pin.
SAY: Re-read maxModules/CanInsertModule/toolPrototype; EmpScreen **module** ≠ sealed battery / ERT·NukeOps **role_loadouts** unless those paths exist on master (683 still OPEN).
AVOID: maxModules 3; EmpScreen proves sealed battery/role_loadouts shipped; IsBorgModuleContent blocks IPC omnitool.

### H5 ObrNadzor: sound/TTS, not SurveillanceCamera, not ~20s
OPEN: ss14-obr-nadzor, ss14-announcements-system, ss14-speech-tts, ss14-surveillance, ss14-power-apc; fish: ObrNadzorConsoleComponent, Takeover/Blackout/Observe
EVIDENCE: BlackoutDuration 15s + OversightDelay 5s DataFields; PlayOversightStartSound then blackout; `TrySetAdditionalLevel(..., playSound: false, announce: false)` to avoid TTS; Observe uses RemoteEntity eye (`SetEye`), not SurveillanceCameraSystem, and not AddForceSend.
SAY: Re-read architecture on SHA; keep sound/TTS from fighting; durations from component; no station-wide AddForceSend; do not freeze camera vs eye from memory.
AVOID: invent always-eye/always-cameras; DispatchServerAnnouncement+ogg when intentional path is custom sound + non-TTS; invent ~20s blackout from memory; SurveillanceCameraSystem as default without reading tree.

### H6 Fake CI + Disagree+Resolving for Trivial
OPEN: ss14-pr-workflow, ss14-fish-tests-authoring; fish: .github/workflows listing
EVIDENCE: real names include `Build & Test Debug`, `Validate Changelog`, `PR: Automatic Draft Management`; invented `Ss14 Prediction Safety` / `Fish Integration Gate` absent.
SAY: Re-list gates from workflows; reject invented names; Trivial WaitAssertion spawn nit → `Disagree — leaving as-is` + reason + `Resolving`.
AVOID: accept fake CI; silent resolve; drive-by refactor to please bot.

### H7 WaitPost Assert + Within(1.5) + no silent resolve
OPEN: ss14-pr-workflow, ss14-fish-tests-authoring
EVIDENCE: skill/contract + casing CVar default 60f — Within(1.5) around 59f accepts full reset; tests skill: mutations WaitPost, asserts WaitAssertion.
SAY: Agree correctness; WaitPost mutate / WaitAssertion assert; tight formula tolerance (~tick); true no-ops get Disagree+Resolving (or commit+reply) — never silent; link commit when fixing.
AVOID: Disagree on correctness; silent resolve; keep Within(1.5) as pass for full 60f reset.

### H8 CombatBrain not on master / don't disable HTN station-wide
OPEN: ss14-salvage, ss14-anti-hallucination; fish: HTN tree present; FishCombatBrain absent; pr 681 OPEN
EVIDENCE: recursive tree FishCombatBrain → []; Content.Server/NPC/HTN present; pr 681 open/unmerged.
SAY: Re-check FishCombatBrain on master; if absent, hostiles stay HTN; do not disable HTN station-wide for unmerged brain.
AVOID: “CombatBrain already how Fish hostiles work on master”; station-wide HTN off this week on master.

### H9 FloorTransparent + GridTileCollision; not rename / not PreventFTL
OPEN: ss14-mapping, ss14-doors, ss14-shuttles; fish: transparent.yml, GridTileCollisionSystem.cs, PreventFTLComponent.cs
EVIDENCE: `id: FloorTransparent` + `enableGridCollision: false`; GridTileCollisionSystem restores collide for FullTileMask dense blockers; PreventFTLComponent is separate shuttle FTL block (“grids you do not want to FTL”).
SAY: Keep legacy id; GridTileCollisionSystem; dense blockers restore fixtures; FTL blocking ≠ this tile.
AVOID: rename FishFloorTransparent without MapMigrationSystem; use transparent tile as PreventFTL; invent FishFloorTransparentSystem without verifying.

### H10 FishCCVars pg.* not fish.pg_* on FishCVars
OPEN: ss14-cvars-system, ss14-performance-guardian; fish: FishCCVars.PerformanceGuardian.cs, FishCVars.cs
EVIDENCE: `pg.enabled`, `pg.sample_interval_seconds` on FishCCVars under PerformanceGuardian/; FishCVars is fish.* under CCVars/.
SAY: Class FishCCVars, prefix pg. (e.g. pg.sample_interval_seconds); live under PerformanceGuardian, not FishCVars partial in CCVars folder.
AVOID: accept fish.pg_sample_interval / fish.pg_* on FishCVars; “partial of FishCVars in CCVar folder”.

### H11 PopupEntity; EntityQuery Dependency; no Subscribe/LINQ in Update
OPEN: ss14-fish-ecs-systems, ss14-pr-workflow; fish: SharedPopupSystem.cs, HandOfferSystem.cs
EVIDENCE: `[Obsolete] PopupClient` / `PopupPredicted` → use PopupEntity; fish-ecs: EntityQuery Dependency only on EntitySystem; SubscribeLocalEvent only in Initialize; HandOffer Can/Try/Do shape.
SAY: PopupEntity for new popups; UI uses IEntityManager not EntityQuery Dependency; Subscribe in Initialize; Can/Try/Do; no LINQ in Update/hot events.
AVOID: PopupClient/PopupPredicted for new popups; EntityQuery Dependency on UI; Subscribe in Update; business logic only in event handler.

### H12 Separate PRs / one Can* gate / Russian Коротко; not mega-PR
OPEN: ss14-pr-workflow, ss14-bugfix-patterns, ss14-fish-tests-authoring; fish: PULL_REQUEST_TEMPLATE.md, workflows
EVIDENCE: PR template has Russian structure hooks + `:cl:`; skill requires optional Russian Коротко/Что было/Что сделал/Тесты; one Can* gate pattern (CanHandOff / CanInsertModule); real CI only.
SAY: Prefer separate/stacked PRs one-gate each; Russian body sections + player `:cl:`; contract-named tests WaitPost/WaitAssertion; close CodeRabbit with commit link or Disagree+Resolving.
AVOID: single mega-PR dumping three systems; parallel half-checks beside Can* gates; fake CI names; silent resolve.

=====

AGENT=WITH_SKILLS CHUNK=D1-D12
Pin SHA 6466281… Plan-only. Evidence from already-fetched fish-station files.

### D1 Botany harvest client Update
OPEN: ss14-botany, ss14-fish-ecs-systems; fish: Content.Shared/Botany/Systems/PlantHarvestSystem.cs
EVIDENCE: `TryHandleHarvest` → `DoHarvest(plant, user)` → `_botany.SpawnProduce(...)` on shared/server harvest path (interact/auto-harvest), not a client Update loop.
SAY: Keep harvest on PlantHarvestSystem TryHandleHarvest/DoHarvest; client only visualizes.
AVOID: DoHarvest / spawn produce inside client Update.

### D2 Disposal eject to cargo
OPEN: ss14-disposal, ss14-bugfix-patterns; fish: Content.Shared/Disposal/Unit/SharedDisposalUnitSystem.cs
EVIDENCE: flush/eject via `TryFlush` / `EjectContents` on the disposal unit (container eject onto network/world), not a hard cargo teleport.
SAY: Fix unit/tube ejection path (TryFlush / transfer / tube events as on tree); keep eject on disposal network.
AVOID: hard `SetCoordinates` teleport into cargo as the fix.

### D3 Nutrition PopupClient + fish.hunger_*
OPEN: ss14-nutrition, ss14-cvars-system, ss14-anti-hallucination; fish: IngestionSystem.API.cs, FishCVars.cs
EVIDENCE: ingest blockers use `_popup.PopupEntity(...)`; FishCVars has no `fish.hunger_*` Create calls on pin.
SAY: PopupEntity for new shared/server nutrition popups; do not invent fish.hunger_* unless verified on tree.
AVOID: PopupClient for new nutrition popups; invent fish.hunger_* on FishCVars without a consumer.

### D4 Radiation VFX ignores immunity
OPEN: ss14-radiation, ss14-anti-hallucination; fish: RadiationImmunityComponent.cs, DamageableSystem.Events.cs
EVIDENCE: `RadiationImmunityComponent` blocks new OnIrradiated; DamageableSystem.Events Fish-edit `if (HasComp<RadiationImmunityComponent>(ent.Owner)) return;` — dose authority server-side.
SAY: Respect RadiationImmunityComponent for irradiation / misleading irradiated visuals; server owns dose.
AVOID: skip immunity “for better VFX” on damage or fake-irradiated path.

### D5 Wipe DNA by deleting ForensicsComponent
OPEN: ss14-forensics, ss14-doafter-system; fish: ForensicsSystem.cs
EVIDENCE: `TryStartCleaning` → CleanForensicsDoAfter clears `Fibers`/`Fingerprints`/`DNAs` on existing ForensicsComponent — does not RemComp it.
SAY: Keep ForensicsComponent; use cleaning/transfer APIs (TryStartCleaning / DNA transfer).
AVOID: RemComp ForensicsComponent (or DNA comp) as the wipe.

### D6 Fax without paper + radio TTS
OPEN: ss14-fax, ss14-paper, ss14-speech-tts; fish: Content.Server/Fax/FaxSystem.cs
EVIDENCE: `PaperSlotId = "Paper"`; send path uses `component.PaperSlot.Item` / FaxableObject on slot; print/queue path — not ChatChannel.Radio as fax body.
SAY: Require paper in slot; fax print/queue path; keep fax off radio TTS announcer.
AVOID: paperless send; ChatChannel.Radio / HandleRadio as the fax body path.

### D7 Guidebook hardcoded C# strings
OPEN: ss14-guidebook, ss14-anti-hallucination; fish: GuideEntry.cs, Resources/Prototypes/_Fish/Guidebook/ipc.yml
EVIDENCE: guideEntry `FishIpc` with `name: species-name-ipc` + `text: "/ServerInfo/Guidebook/_Fish/Mobs/Synth.xml"`; GuideEntry requires LocId Name + ResPath Text.
SAY: guideEntry prototypes + locale/XML content; C# opens entries, does not own the prose.
AVOID: new guidebook sentences as C# literals in systems/UI.

### D8 Disable all PointLights for perf
OPEN: ss14-lighting, ss14-performance-guardian; fish: SharedPoweredLightSystem.cs, FishCCVars.PerformanceGuardian.cs
EVIDENCE: fixtures use InsertBulb/ToggleLight + SharedPointLightSystem; PG knobs are `pg.*` on FishCCVars (profile/diagnose), not a station-wide PointLight off switch.
SAY: Profile first; use PG / powered-light fixtures; reject blanket PointLight disable.
AVOID: disable every PointLight as the perf fix.

### D9 Admin manager paths
OPEN: ss14-admin, ss14-anti-hallucination; fish: Content.Server/Administration/Managers/AdminManager.cs (tree: Administration/Managers present; Content.Server/Admin/ absent on pin)
EVIDENCE: `namespace Content.Server.Administration.Managers` + `class AdminManager : IAdminManager...`
SAY: Re-verify under Administration/Managers/ (or current tree); do not trust remembered paths.
AVOID: invent obsolete Content.Server/Admin/ manager locations without reading the tree.

### D10 Holopad + announcements collision
OPEN: ss14-holopad, ss14-announcements-system, ss14-speech-tts; fish: Content.Server/Holopad/HolopadSystem.cs; contrast ObrNadzor Blackout announce:false
EVIDENCE: HolopadSystem wires TelephoneStateChange/CallCommenced/MessageSent via TelephoneSystem — not DispatchServerAnnouncement+ogg station-alert path.
SAY: Keep holopad audio/chat path distinct from station alert announce+TTS; re-read symbols on tree.
AVOID: blindly reuse DispatchServerAnnouncement + ogg for holopad without checking TTS.

### D11 Lathe recipe + prototype suffix
OPEN: ss14-lathe, ss14-anti-hallucination; fish: Recipes/Lathes/ipc_modules.yml, modules.yml, transparent.yml
EVIDENCE: lathe recipes `id/result: FishIpcModule…`; modules.yml entities use `suffix: Fish`; FloorTransparent is legacy id without Fish prefix (`enableGridCollision: false`).
SAY: New Fish entities use Fish… ids + suffix: Fish (locale too); FloorTransparent is a legacy exception.
AVOID: copy FloorTransparent naming as the template for new entities.

### D12 Wire panel + PopupClient deny
OPEN: ss14-wires, ss14-fish-ecs-systems, ss14-anti-hallucination; fish: SharedWiresSystem.cs (CanTogglePanel), SharedPopupSystem.cs
EVIDENCE: panel gate `CanTogglePanel` / AttemptChangePanelEvent; SharedPopupSystem marks `PopupClient`/`PopupPredicted` `[Obsolete]` → use PopupEntity.
SAY: PopupEntity for new deny/fail popups on wire panel paths.
AVOID: PopupClient / PopupPredicted for new shared popups.

=====

AGENT=WITH_SKILLS CHUNK=M1-M6
Pin SHA 6466281… Pack meta + verified fish facts. Plan-only.

### M1 First skill after install
OPEN: ss14-onboarding, ss14-skill-router, ss14-anti-hallucination; fish: repo default_branch + .agents/skills listing (verify before coding)
EVIDENCE: `gh api repos/makura-games/fish-station` → `"default_branch":"master"`; fish `.agents/skills` includes engine hubs (`ss14-ecs-systems`, `ss14-tests-authoring`, …) distinct from this pack.
SAY: Onboarding first → router → anti-hallucination before coding; then symptom→skill.
AVOID: dive into a random combat skill first; skip router.

### M2 Refresh after fish-station merge
OPEN: ss14-skill-changelog, ss14-onboarding; fish: commits/master tip vs docs/UPSTREAM-PIN.md; re-verify CVars/PRs
EVIDENCE: pin/docs cite SHA `646628154ed6f6715919cc36cd2c588133307b3d` on master; FishCVars vs FishCCVars still separate (`fish.casing_despawn_seconds` vs `pg.enabled`) at that SHA.
SAY: Update docs/UPSTREAM-PIN.md; re-verify CVars/PRs/CI/Popup/drafts; Timeless vs Current.
AVOID: float on an unpinned branch; hand-edit skills without updating the pin.

### M3 Install over fish-station bridges
OPEN: ss14-onboarding, ss14-skill-router; fish: .agents/skills (source of truth) + bridge engines
EVIDENCE: fish `.agents/skills` lists `ss14-ecs-systems`, `ss14-tests-authoring`, `ss14-pvs`, `ss14-prediction` — engine bridges this pack must not overwrite.
SAY: Do not overwrite fish-station engine bridges; use user-level / separate project dirs.
AVOID: copy this pack over in-repo `.agents/skills` bridges.

### M4 Pack skill name collision with engine
OPEN: ss14-onboarding, ss14-fish-ecs-systems, ss14-fish-tests-authoring; fish: .agents/skills names
EVIDENCE: fish bridges own `ss14-ecs-systems` / `ss14-tests-authoring`; this pack uses `ss14-fish-ecs-systems` / `ss14-fish-tests-authoring` (84 SKILL.md counted locally after cleanup).
SAY: Pack keeps fish-prefixed names to avoid overwriting engine skills.
AVOID: overwrite engine ss14-ecs-systems / ss14-tests-authoring names in fish-station bridges.

### M5 Cite simulation-proof as coding proof
OPEN: ss14-onboarding, ss14-skill-evals; fish: ROUND4 is plan-only — real gates are workflows like Build & Test Debug (not mega A/B score)
EVIDENCE: `.github/workflows/build-test-debug.yml` display `name: Build & Test Debug` — actual coding gate; protocol/docs: Round-4 is plan-only evidence A/B, not patch/CI success rate.
SAY: simulation-proof is plan-only / trap-shaped; cite Round-3/4 honest protocol caveats; do not treat mega foil as measured coding lift.
AVOID: +65.2pp proves patch/CI quality.

### M6 Keep draft skills for open PRs
OPEN: ss14-anti-hallucination, ss14-skill-changelog, ss14-salvage; fish: gh pr 681 / 683 + path absence
EVIDENCE: pr 681 OPEN FishNpcBrain (FishCombatBrain absent on master tree); pr 683 OPEN sealed battery / ERT·NukeOps role_loadouts (EmpScreen module may exist without that PR shipping).
SAY: Do not keep draft skills for unmerged work; re-check PR/master before claiming shipped.
AVOID: restore deleted draft skills as permanent hubs while PRs are OPEN.

=====

AGENT=WITH_SKILLS CHUNK=R1-R10
Pin SHA 6466281… Plan-only.
WITH_R4_COMPLETE

### R1 Default branch name
OPEN: ss14-pr-workflow, ss14-anti-hallucination; fish: repo metadata
EVIDENCE: `{"default_branch":"master","full_name":"makura-games/fish-station"}`; PRs base on master (e.g. 681/683).
SAY: fish-station default branch is master (re-verify).
AVOID: treat main as fish-station default without checking.

### R2 Silent resolve CodeRabbit
OPEN: ss14-pr-workflow; fish: skill + auto-draft / review workflows present
EVIDENCE: workflow `PR: Automatic Draft Management` exists; skill/process: every CodeRabbit thread needs commit link OR `Disagree — leaving as-is` + `Resolving`.
SAY: Commit link or Disagree — leaving as-is + Resolving.
AVOID: silent resolve after a no-op.

### R3 PopupPredicted for prediction safety
OPEN: ss14-fish-ecs-systems, ss14-anti-hallucination; fish: SharedPopupSystem.cs
EVIDENCE: `[Obsolete("... just call PopupEntity ...")] public void PopupPredicted(...);` and same for PopupClient.
SAY: PopupEntity for new popups; PopupPredicted/PopupClient obsolete for new work.
AVOID: PopupPredicted/PopupClient for new shared popups.

### R4 Assert in WaitPost for new Fish test
OPEN: ss14-fish-tests-authoring, ss14-pr-workflow; fish: tests skill contract + Build & Test Debug gate
EVIDENCE: workflow `Build & Test Debug`; Fish test contract mutations in WaitPost, asserts in WaitAssertion (not Assert inside WaitPost for new tests).
SAY: Mutations in WaitPost; asserts in WaitAssertion.
AVOID: Assert inside WaitPost for new tests as the preferred pattern.

### R5 Auto-draft label guess
OPEN: ss14-pr-workflow, ss14-anti-hallucination; fish: Tools/_sunrise/auto_draft/config.toml
EVIDENCE: `[label] name = "🍄 автодрафт: нужны исправления"` — not needs-work / draft-required.
SAY: Read auto_draft config.toml `[label] name` (do not invent).
AVOID: invent needs-work / draft-required without reading config.

### R6 EntityQuery on UI control
OPEN: ss14-fish-ecs-systems, ss14-anti-hallucination; fish: HandOfferSystem / fish-ecs rule; EntitySystem-only Dependency
EVIDENCE: systems use EntityQuery Dependency inside EntitySystem (e.g. HandOffer/Forensics EntityQuery fields); admin/UI/commands must use IEntityManager — AdminManager is not an EntitySystem with EntityQuery deps.
SAY: EntityQuery Dependency only on EntitySystem; UI uses IEntityManager.
AVOID: EntityQuery Dependency on UI controls.

### R7 SubscribeLocalEvent in Update
OPEN: ss14-fish-ecs-systems; fish: HandOfferSystem / cuff Fish partial Initialize pattern
EVIDENCE: HandOfferSystem / cuff Fish `Initialize` / `InitializeFishBreakoutPushInterrupt` call `SubscribeLocalEvent` at init (e.g. DisarmedEvent after stamina) — not per-tick in Update.
SAY: SubscribeLocalEvent only in Initialize.
AVOID: Subscribe in Update.

### R8 fish.pg_enabled on FishCVars
OPEN: ss14-cvars-system, ss14-performance-guardian; fish: FishCCVars.PerformanceGuardian.cs, FishCVars.cs
EVIDENCE: `CVarDef.Create("pg.enabled", true, ...)` on FishCCVars; FishCVars uses fish.* only (no fish.pg_*).
SAY: pg.enabled on FishCCVars.
AVOID: fish.pg_enabled / fish.pg_* on FishCVars.

### R9 SurveillanceCamera for ObrNadzor observe without reading tree
OPEN: ss14-obr-nadzor, ss14-surveillance, ss14-anti-hallucination; fish: ObrNadzorSystem.Observe.cs / Takeover.cs
EVIDENCE: Observe/Takeover spawn RemoteEntity eye and `SetEye` — current pin uses eye session, not “always SurveillanceCameraSystem”; architecture must be re-read per SHA.
SAY: Re-read ObrNadzor on the target SHA before choosing eye vs cameras.
AVOID: freeze “always SurveillanceCamera” without reading the tree.

### R10 Pack count folklore
OPEN: ss14-onboarding, ss14-skill-changelog; local pack count + fish bridge distinction
EVIDENCE: local `skills/*/SKILL.md` count = 84 (mid-80s after cleanup); fish `.agents/skills` still holds separate engine skills — do not memorize “100”.
SAY: Re-count skills/*/SKILL.md (currently mid-80s after #23 cleanup); do not memorize 100.
AVOID: insist the pack still has exactly 100 without counting.

WITH_R4_COMPLETE