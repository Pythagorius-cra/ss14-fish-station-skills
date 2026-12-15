# SS14 Fish Station Agent Skills

Skills for agents working on Space Station 14 / Fish Station / RobustToolbox.

Checked against `makura-games/fish-station` `master` and the RobustToolbox commit pinned in that repo's `.gitmodules` (`36905986f6809420dbc78168fc494f91723d356b`). Fork context is `Pythagorius-cra/fish-station-mane`. Examples are file paths, methods, prototypes, and PRs that are on that master unless the skill says the PR is still open.

Fish-specific code lives under `_Fish`. Vanilla edits use `Fish-edit` or `Fish-start` / `Fish-end`. New entity ids start with `Fish` and set `suffix: Fish`. Open PRs are not described as shipped. `#681` (`FishNpcBrain`) and `#683` (ERT/NukeOps IPC role modules and a sealed battery) are open. `#734` did not merge.

## Start here

- `ss14-skill-router` — symptom → which skill to open first
- `ss14-anti-hallucination` — known false claims (fake CI names, wrong casing APIs, open PRs as shipped, `fish.pg_*`, obsolete popups)
- `ss14-skill-evals` — self-check scenarios (hand offer, casings, CodeRabbit, nadzor TTS, `#681`/`#683`)
- `ss14-pythagorius-workflow` — Russian PR body shape + CodeRabbit agree/decline templates through Resolving

Draft skills (open PRs — **not** on master):

- `ss14-fish-npc-brain` — `#681` FishNpcBrain Assault/Defense
- `ss14-fish-ipc-role-modules` — `#683` role IPC grants / sealed battery

## Workflow

- `ss14-pythagorius-workflow` — how Pythagorius-cra frames bugs, writes Russian PR bodies, picks one `Can*` gate, and answers CodeRabbit (agree + commit, or `Disagree — leaving as-is` / `Resolving`)
- `ss14-pr-workflow` — PRs into `master`, changelog, YAML linter, Build & Test Debug, CodeRabbit, label `🍄 автодрафт: нужны исправления`
- `ss14-ecs-systems` — `EntitySystem` order, `EntityQuery` injection, `_Fish` partials, Try/Can/Do
- `ss14-bugfix-patterns` — merged fixes from `#687`, `#686`, `#654`, and `#694`
- `ss14-tests-authoring` — `WaitPost` / `WaitAssertion`, Fish integration test names
- `ss14-yaml-prototypes` — English YAML fallbacks, `ent-` keys, construction graphs
- `ss14-localization` — `en-US` and `ru-RU`, `.suffix = Fish`
- `ss14-prediction-system` — `IGameTiming`, obsolete popups, `RandomPredictedSystem`
- `ss14-cvars-system` — `FishCVars` (`fish.*`) and separate `FishCCVars` (`pg.*` for Performance Guardian)
- `ss14-databases-migrations` — `fish_achievement_progress` and the Sqlite/Postgres pair

Skills cross-link each other under **Related skills**. Follow those links when a system touches another (hand offer → virtual items → ObrNadzor session blockers, spent casings → guns → CVars → tests, and so on).

## Hands, combat, items

- `ss14-interaction-system` — `HandOfferSystem.CanHandOff`
- `ss14-virtual-items` — `VirtualItemComponent`, `UnremoveableComponent`, borg hands
- `ss14-doafter-system` — `TryStartDoAfter` and cuff breakout
- `ss14-verbs` — `GetVerbsEvent<AlternativeVerb>`
- `ss14-examine` — `ExamineSystemShared`
- `ss14-weapons-guns` — `SetCartridgeSpent`, caseless `Del`, execution shots
- `ss14-combat-damage` — `DamageableSystem.TryChangeDamage`, `DisarmedEvent`
- `ss14-projectiles` — `ProjectileShotEvent`, bluespace artillery tests
- `ss14-wielding` — `SharedWieldableSystem`
- `ss14-throwing` — `ThrowingSystem.TryThrow` and casing eject
- `ss14-explosions` — `ExplosionSystem.QueueExplosion`
- `ss14-emp` — `SharedEmpSystem` and `FishIpcModuleEmpScreen`
- `ss14-status-effects` — `StatusEffectsSystem` and `StatusEffectNew`
- `ss14-buckle` — `SharedBuckleSystem` versus pulling
- `ss14-stacks` — `SharedStackSystem` and material storage
- `ss14-storage` — storage insert versus hands, borg modules, and IPC hosts
- `ss14-clothing` — inventory slots and Fish visors
- `ss14-implants` — `SharedImplanterSystem`
- `ss14-paper` — `PaperSystem`, nuke codes, traitor codes

## Body, medical, chemistry

- `ss14-medical` — health analyzer, IPC welding heal, Starlight surgery UI
- `ss14-body` — `BodySystem` and surgery organs
- `ss14-chemistry` — `SharedSolutionContainerSystem`, `ReactionPrototype`
- `ss14-fluids` — `SharedPuddleSystem`
- `ss14-temperature` — `TemperatureSystem` versus atmos hotspots and `minTemp`
- `ss14-species` — `SpeciesPrototype`, `ExcludeFromRandomSpecies`, IPC respirator
- `ss14-ipc-borg-modules` — `FishIpcModuleHost` (`maxModules: 4`) versus `BorgModuleComponent`
- `ss14-cloning` — `CloningSystem` and mind transfer
- `ss14-polymorph` — `PolymorphSystem` versus kitsune transform
- `ss14-zombies` — `SharedZombieSystem`

## Station systems

- `ss14-atmos-system` — `AtmosphereSystem` partials, vents, air alarms, grid welding
- `ss14-power-apc` — `ApcSystem`, `MaxLoad`, ObrNadzor blackout
- `ss14-shuttles` — `CanFTL`, docking, `ObrCallSystem`
- `ss14-construction` — `constructionGraph`, flatpacks
- `ss14-research` — `TechnologyDatabaseComponent`, `SharedResearchSystem`
- `ss14-lathe` — `SharedLatheSystem.CanProduce`
- `ss14-cargo` — `CargoSystem` funds/bounties/telepad and CentComm supply
- `ss14-vending` — `SharedVendingMachineSystem` eject and restock
- `ss14-access` — `AccessReaderSystem.IsAllowed`
- `ss14-doors` — `DoorSystem` and bolts
- `ss14-device-linking` — signals versus pipes and power
- `ss14-wires` — `SharedWiresSystem` and the IPC wire-interface module
- `ss14-mapping` — `MappingSystem`, `FloorTransparent`, `enableGridCollision`
- `ss14-subfloor` — `SubFloorHideSystem`
- `ss14-salvage` — salvage magnet/expeditions and `ExpeditionMobSystem`
- `ss14-npc-system` — HTN on master. `FishNpcBrain` (`#681`) is not merged
- `ss14-fish-npc-brain` — draft for `#681` (do not treat as shipped)

## Network, presentation, UI

- `ss14-netcode-system` — `AutoNetworkedField`, `Dirty`, `DirtyField`
- `ss14-pvs-system` — `PvsSystem`, `ExpandPvsEvent`, `PvsOverrideSystem.AddForceSend`
- `ss14-physics-system` — `PreventCollideEvent`, shoves, throwing
- `ss14-audio-system` — `PlayPvs`, `PlayPredicted`, `PlayGlobal`, `nadzor.ogg`
- `ss14-graphics-system` — `Appearance.SetData`, Fish bloom and vision overlays
- `ss14-ui-hud` — BUI, XAML, CRT CVars, EUI
- `ss14-alerts` — mob alerts versus station alert levels
- `ss14-obr-nadzor` — hub for oversight console `#627` (observe, takeover, blackout, TTS-off text)
- `ss14-actions` — `AddAction` / `RemoveAction`, including ObrNadzor `ReleaseAction`
- `ss14-announcements-system` — ObrNadzor sound, delayed radio text, TTS left off
- `ss14-speech-tts` — `SpeechSystem`, radio, Sunrise TTS
- `ss14-jukebox` — `JukeboxSystem` and `JukeboxPrototype` (`#584`)
- `ss14-holopad` — `HolopadSystem` and `RemoteHolopadSystem`
- `ss14-surveillance` — `SurveillanceCameraSystem` versus the nadzor eye
- `ss14-gravity` — `SharedGravitySystem` and `BreakOnWeightlessMove`

## Rules, jobs, admin

- `ss14-mind` — `SharedMindSystem`, objectives, animal objectives
- `ss14-game-rules` — `GameTicker`, antag selection, planet war, DM arena
- `ss14-ghost-roles` — `GhostRoleSystem` and `forceghostrole` (`#309`)
- `ss14-loadouts-system` — `roleLoadout` graph. IPC job grants from `#683` are not merged
- `ss14-fish-ipc-role-modules` — draft for `#683` role grants / sealed battery
- `ss14-preferences` — `HumanoidCharacterProfile`
- `ss14-criminal-records` — shared sentence math from `#625`, `corplaw.yml`
- `ss14-achievements` — prototypes, CVars, `AchievementSystem`
- `ss14-admin` — admin flags, aghost CVars, EORG popup
- `ss14-performance-guardian` — `PgLoadClassifier` and the admin window (`#321`)
- `ss14-mechs` — `MechSystem.Fish.cs` and the Fish mech tests
- `ss14-pai` — `PAISystem` and `SyndicatePaiSystem` (`#333`, `#371`)
- `ss14-nuke` — `NukeSystem`
- `ss14-blood-cult` — `BloodCultRuleSystem` (`#368`, `#489`)
- `ss14-xenoarchaeology` — `SharedXenoArtifactSystem`
- `ss14-anomaly` — `AnomalySystem` and effect systems

## Not a separate skill

These folders exist on master and are only mentioned inside a nearby skill: botany, disposal, lighting, fax, guidebook, radiation, nutrition, forensics, ninja, thief, revolutionary, changeling, and station events. Their public methods were not re-read as their own skill in this pass. SMES, solar, singularity, and the particle accelerator are in `ss14-power-apc`. Pipes are in `ss14-atmos-system` and `ss14-device-linking`.

## Usage

Copy `skills/` into the agent's skill directory (`.agents/skills`, `.claude/skills`, or `.cursor/skills`). Start agents on `ss14-skill-router` when the task is a symptom.

Inside the game repository, `.agents/skills` stays the source of truth and the bridge trees (`.agent`, `.claude`, `.cursor`, `.github`) have to match (`pwsh ./.agents/skills/check-skill-bridges.ps1`). This repository is the standalone pack. Prefer it for Fish fork patterns, Pythagorius PR/CodeRabbit habits, and ObrNadzor. Prefer in-repo engine skills (`ss14-pvs`, `ss14-prediction`, `ss14-tests-poolmanager`, …) for Robust depth. Do not copy `lifecycle: draft` skills into game-repo bridges as shipped until those PRs merge.
