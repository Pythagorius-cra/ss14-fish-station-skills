# SS14 Fish Station Agent Skills

Detailed, universal skills for AI agents working on Space Station 14 / Fish Station / RobustToolbox.

Generated from analysis of:
- Fork: Pythagorius-cra/fish-station-mane
- Original: makura-games/fish-station
- All merged and open PRs by Pythagorius-cra
- Existing .agents/skills and rules
- Two passes: draft + refinement with real PR examples, conflict resolution, reviewer feedback patterns

## Skills

- `ss14-pr-workflow` — full PR cycle, conflicts, reviewer comments, CodeRabbit, checklists
- `ss14-ecs-systems` — EntitySystem architecture, prediction, hot-path, partial classes
- `ss14-bugfix-patterns` — patterns from real fixes (hand offer, casings, handcuffs, IPC, etc.)
- `ss14-tests-authoring` — writing stable integration tests

More system-specific skills will be added after scanning all systems.

## Usage

Copy the `skills/` folder into your agent's skill directory (`.agents/skills`, `.claude/skills`, etc.).
