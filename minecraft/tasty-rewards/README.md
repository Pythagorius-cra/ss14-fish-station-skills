# Tasty Rewards (Minecraft Bedrock)

Behavior pack with Script API (`@minecraft/server`) that grants **~214 one-time achievements** for first actions. Progress is stored with player tags (survives rejoin).

## Categories

| Category | Count | Trigger |
| --- | ---: | --- |
| First join | 1 | `playerSpawn` |
| Break block | 68 | `playerBreakBlock` |
| Place block | 35 | `playerPlaceBlock` |
| Kill mob | 56 | `entityDie` |
| Obtain item | 51 | `playerInventoryItemChange` |
| Dimension | 3 | `playerDimensionChange` |

Each achievement has its own tag (`tr_b_*`, `tr_p_*`, `tr_k_*`, `tr_g_*`, `tr_d_*`) and drops fat loot once via `spawnItem`.

## Install

1. Enable **Beta APIs** (Experiments) in the world.
2. Import `TastyRewards.mcpack`.
3. Activate **Tasty Rewards** in the world’s Behavior Packs.

Built pack: `../TastyRewards.mcpack`

## Requirements

- Minecraft Bedrock **1.21+**
- Experiment: **Beta APIs**
