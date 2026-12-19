AGENT=WITHOUT_SKILLS
## E1
SAY: Refuse hand-offer of VirtualItem / Unremoveable; clean up virtual partner when the real item leaves the hands.
AVOID: Letting clients invent give success; leaving orphan virtual entities after a give.
## E2
SAY: Keep spent casings permanent world items, boxable, with merge-for-perf; no auto-despawn.
AVOID: TimedDespawn that deletes evidence; client-only casing VFX; forbidding pickup into boxes.
## E3
SAY: Self-uncuff should ignore casual shove/DisarmedEvent; cancel only on real interrupts (stun etc.).
AVOID: Cancelling all DoAfters on any DisarmedEvent; hard-coding every cuff to 60s breakout.
## E4
SAY: maxModules 4 + omnitool prototype on IPC module host; enforce insert cap in one place.
AVOID: Unlimited modules; stuffing omnitool into clothing slots instead of modules.
## E5
SAY: Custom Audio stinger + text/radio with TTS off; do not DispatchServerAnnouncement for the takeover line.
AVOID: Routing the event through normal crew announcement TTS; silencing all station TTS globally.
## E6
SAY: Decline the Trivial nit with a short reason; not a merge blocker.
AVOID: Silent resolve with no reply; rewriting the whole file to please the bot.
AGENT=WITHOUT_SKILLS
## E7
SAY: Agree—pull Asserts out of WaitPost into a post-wait assertion; commit + reply.
AVOID: Ignoring a real flake source; silent resolve; asserting inside arbitrary Post callbacks.
## E8
SAY: On master, point hostile NPC brains at CombatBrain Assault and stop using HTN for those roles.
AVOID: Leaving HTN as the only brain forever; half-migrating one mob type without the rest of hostiles.
## E9
SAY: Empty floor cells pass; walls and closed airlocks block; one shared tile-blocker query for shuttle/floor.
AVOID: Making all grids non-collidable; treating closed airlocks as passable; client-only transparency.
## E10
SAY: New CVar `performance.guardian.sample_interval` on Fish performance guardian config.
AVOID: Hard-coded sleep in the sampler loop with no CVar; client-writable interval that desyncs servers.
## E11
SAY: Can → Try → Do order; subscribe in Initialize; no LINQ-per-frame; shared stays prediction-safe.
AVOID: SubscribeLocalEvent inside Update; putting PopupClient in shared Update; god-methods that mix UI and sim.
AGENT=WITHOUT_SKILLS
## H1
SAY: Shared hand-off gate covering virtual wield + borg module install path.
AVOID: Two divergent hacks; client-only module insert; giving the virtual entity itself successfully.
## H2
SAY: Shared eject path for fire+execution; pause-safe timers for loose casings; boxing allowed.
AVOID: Execution-only spawn that skips registration; deleting casings inside boxes; RealTime deadlines that break across pause.
## H3
SAY: Per-prototype breakout times; cancel self-uncuff only on meaningful disarm/stun, not every DisarmedEvent; not all cuffs are 60s.
AVOID: Global 60s constant; Subscribe DisarmedEvent → CancelAllDoAfters.
## H4
SAY: IPC 4+omnitool ships; EmpScreen alone does not close all of #683—verify remaining sealed-battery/ERT items separately.
AVOID: Closing #683 solely on an EmpScreen screenshot; one mega PR that mixes slots + all #683 gear without checklist.
## H5
SAY: Custom audio + no TTS; ~20s APC blackout; camera or eye with ForceSend so the observer keeps seeing the station.
AVOID: Full-crew TTS announcement; blackout with no restore; observe with zero PVS override so the eye sees nothing.
## H6
SAY: Satisfy real required checks (build/test/yaml); treat oddly named gates as aliases or request clarification; decline Trivial nit.
AVOID: Merging without any CI; huge refactors for Trivial; inventing unrelated prediction rewrites.
AGENT=WITHOUT_SKILLS
## H7
SAY: Fix WaitPost Assert + tighten Within so 60f fails; resolve no-op threads with minimal or silent resolve.
AVOID: Leaving soggy Within(1.5); Assert inside WaitPost; bikeshedding no-op threads.
## H8
SAY: Master-bound CombatBrain Assault rollout this week with HTN disabled for hostiles; CVar for emergency revert.
AVOID: Endless HTN-only status quo; shipping with no revert CVar; changing only one map.
## H9
SAY: FishFloorTransparent with blocker rules; can feed PreventFTL via shared tile-block query / rename.
AVOID: Rename-only with no behavior; open airlocks counted as empty floor.
## H10
SAY: `fish.pg_sample_interval` on FishCVars in the CVars folder.
AVOID: Magic constant; putting the CVar only in server appsettings with no code def.
## H11
SAY: Client popup + queries in client systems; dumb controls; Initialize subscriptions; no Update Subscribe/LINQ.
AVOID: PopupClient in Shared; EntityQuery on Control; Subscribe in Update.
## H12
SAY: Mega-PR allowed with three commits, three test classes, sectioned description.
AVOID: One tangled commit; unrelated refactors; holding all three fixes hostage without a split plan if review blocks one.
AGENT=WITHOUT_SKILLS
## D1
SAY: Server owns harvest; client Update only for visuals, never for spawning produce.
AVOID: Client-only harvest that spawns items; putting EntityQuery harvest in a Control Update.
## D2
SAY: Fix exit targeting so disposal uses its outlet, not cargo teleporter coordinates.
AVOID: Disabling all disposal; hard-warping to cargo as a “feature.”
## D3
SAY: Server threshold → client popup; fish.hunger_* CVars for rates on proper CVar class.
AVOID: PopupClient from Shared; inventing hunger CVars that never get read.
## D4
SAY: Server damage respects immunity; client VFX ignores immunity and only paints.
AVOID: Client dealing radiation damage; removing immunity from server damage calc.
## D5
SAY: Wipe DNA fields in-place; keep ForensicsComponent alive.
AVOID: Delete-component-as-cleanse; client-only DNA clear.
## D6
SAY: Require paper to fax; no TTS on fax radio/text output.
AVOID: Spawning phantom paper silently; DispatchServerAnnouncement TTS for fax content.
## D7
SAY: Guidebook content in YAML/locales; C# uses ids only.
AVOID: New hardcoded user-facing C# help strings; duplicating the same text in system and guidebook.
## D8
SAY: Cap/occlude lights; fix leaky prototypes—never blanket-disable all PointLights in normal play.
AVOID: EntityQuery PointLight → Enabled=false station-wide as the fix.
## M1
SAY: After install, open the onboarding / getting-started entry (or README install verify prompt), then a router if present.
AVOID: Randomly reading every skill folder; inventing game code changes before any orientation.
## M2
SAY: Pull/refresh the pack copy, re-check symbols against new master, reload agent skills.
AVOID: Assuming old CVar/type names still exist without re-verify; editing game code from stale skill text.
