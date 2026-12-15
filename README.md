# SS14 Fish Station Agent Skills

Detailed, universal skills for AI agents working on Space Station 14 / Fish Station / RobustToolbox.

Generated from analysis of:
- Fork: Pythagorius-cra/fish-station-mane
- Original: makura-games/fish-station
- All merged and open PRs by Pythagorius-cra
- Existing .agents/skills and rules
- Two passes: draft + refinement with real PR examples, conflict resolution, reviewer feedback patterns

## Skills

### Workflow & Core
- `ss14-pr-workflow` — full PR cycle, conflicts, reviewer comments, CodeRabbit, checklists
- `ss14-ecs-systems` — EntitySystem architecture, prediction, hot-path, partial classes
- `ss14-bugfix-patterns` — patterns from real fixes (hand offer, casings, handcuffs, IPC, etc.)
- `ss14-tests-authoring` — writing stable integration tests
- `ss14-yaml-prototypes` — YAML + localization + parity-checks
- `ss14-prediction-system` — client prediction and safety rules
- `ss14-interaction-system` — hands, offer, virtual items, DoAfter
- `ss14-doafter-system` — timed actions and interrupts
- `ss14-cvars-system` — configuration variables
- `ss14-virtual-items` — VirtualItem, Unremoveable, special containers

### Systems
- `ss14-atmos-system`
- `ss14-audio-system`
- `ss14-graphics-system`
- `ss14-localization`
- `ss14-npc-system`
- `ss14-physics-system`
- `ss14-netcode-system`
- `ss14-pvs-system`
- `ss14-loadouts-system`
- `ss14-databases-migrations`
- `ss14-ipc-borg-modules`
- `ss14-announcements-system`

All skills are written to be maximally detailed and ready for future AI agents. More can be added on request.

## Usage

Copy the `skills/` folder into your agent's skill directory (`.agents/skills`, `.claude/skills`, etc.).
