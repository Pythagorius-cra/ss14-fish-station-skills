import { world, system, ItemStack } from "@minecraft/server";

/**
 * Drop reward items at the player and send a chat message.
 * Uses spawnItem so rewards land in the world (not forced into inventory).
 */
function giveReward(player, items, message) {
  for (const [id, count] of items) {
    try {
      player.dimension.spawnItem(new ItemStack(id, count), player.location);
    } catch (e) {
      console.warn("Tasty Rewards spawnItem error: " + e);
    }
  }
  if (message) {
    player.sendMessage(message);
  }
}

function isLogBlock(typeId) {
  // oak_log, birch_log, mangrove_log, stripped_oak_log, etc.
  return typeId.endsWith("_log");
}

function isBasicMob(typeId) {
  return (
    typeId === "minecraft:zombie" ||
    typeId === "minecraft:skeleton" ||
    typeId === "minecraft:creeper" ||
    typeId === "minecraft:zombie_villager" ||
    typeId === "minecraft:husk" ||
    typeId === "minecraft:stray"
  );
}

// 1) First join / first spawn in this world
world.afterEvents.playerSpawn.subscribe((event) => {
  const player = event.player;
  if (player.hasTag("tasty_rewards_joined")) {
    return;
  }
  player.addTag("tasty_rewards_joined");
  player.sendMessage(
    "§6[Tasty Rewards] Система одноразовых наград активирована! Сломай любой блок для проверки."
  );
});

// 2) One-time block break rewards
world.afterEvents.playerBreakBlock.subscribe((event) => {
  const player = event.player;
  const id = event.brokenBlockPermutation.type.id;

  if (isLogBlock(id) && !player.hasTag("reward_wood")) {
    player.addTag("reward_wood");
    giveReward(
      player,
      [
        ["minecraft:apple", 8],
        ["minecraft:bread", 16],
      ],
      "§aНаграда за дерево (один раз)!"
    );
    return;
  }

  if (
    (id === "minecraft:stone" || id === "minecraft:cobblestone") &&
    !player.hasTag("reward_stone")
  ) {
    player.addTag("reward_stone");
    giveReward(
      player,
      [
        ["minecraft:iron_ingot", 4],
        ["minecraft:coal", 16],
      ],
      "§7Награда за камень (один раз)!"
    );
    return;
  }

  if (
    (id === "minecraft:iron_ore" || id === "minecraft:deepslate_iron_ore") &&
    !player.hasTag("reward_iron_ore")
  ) {
    player.addTag("reward_iron_ore");
    giveReward(
      player,
      [
        ["minecraft:iron_ingot", 16],
        ["minecraft:golden_apple", 2],
      ],
      "§fНаграда за железную руду (один раз)!"
    );
    return;
  }

  if (
    (id === "minecraft:diamond_ore" || id === "minecraft:deepslate_diamond_ore") &&
    !player.hasTag("reward_diamond_ore")
  ) {
    player.addTag("reward_diamond_ore");
    giveReward(
      player,
      [
        ["minecraft:diamond", 12],
        ["minecraft:enchanted_golden_apple", 1],
      ],
      "§bНаграда за алмазы (один раз)!!!"
    );
    return;
  }

  if (id === "minecraft:ancient_debris" && !player.hasTag("reward_debris")) {
    player.addTag("reward_debris");
    giveReward(
      player,
      [
        ["minecraft:netherite_scrap", 8],
        ["minecraft:diamond_block", 4],
      ],
      "§5Награда за древний обломок (один раз)!"
    );
  }
});

// 3) One-time inventory appearance rewards
world.afterEvents.playerInventoryItemChange.subscribe((event) => {
  const player = event.player;
  const item = event.itemStack;
  if (!item) {
    return;
  }

  if (item.typeId === "minecraft:diamond" && !player.hasTag("reward_got_diamond")) {
    player.addTag("reward_got_diamond");
    giveReward(
      player,
      [
        ["minecraft:diamond", 8],
        ["minecraft:golden_apple", 2],
      ],
      "§bАлмаз получен (один раз)!"
    );
    return;
  }

  if (item.typeId === "minecraft:iron_ingot" && !player.hasTag("reward_got_iron")) {
    player.addTag("reward_got_iron");
    giveReward(
      player,
      [
        ["minecraft:iron_ingot", 8],
        ["minecraft:iron_pickaxe", 1],
      ],
      "§fЖелезо получено (один раз)!"
    );
  }
});

// 4) One-time mob kill rewards
world.afterEvents.entityDie.subscribe((event) => {
  const killer = event.damageSource.damagingEntity;
  if (!killer || killer.typeId !== "minecraft:player") {
    return;
  }

  const player = killer;
  const dead = event.deadEntity.typeId;

  if (isBasicMob(dead) && !player.hasTag("reward_basic_mob")) {
    player.addTag("reward_basic_mob");
    giveReward(player, [["minecraft:golden_apple", 1]], "§aМоб убит (один раз)!");
    return;
  }

  if (dead === "minecraft:ender_dragon" && !player.hasTag("reward_dragon")) {
    player.addTag("reward_dragon");
    giveReward(
      player,
      [
        ["minecraft:nether_star", 2],
        ["minecraft:elytra", 1],
      ],
      "§6Дракон убит (один раз)!"
    );
  }
});

// 5) One-time nether entry reward
world.afterEvents.playerDimensionChange.subscribe((event) => {
  const player = event.player;
  if (event.toDimension.id !== "minecraft:nether") {
    return;
  }
  if (player.hasTag("reward_nether")) {
    return;
  }
  player.addTag("reward_nether");
  giveReward(
    player,
    [
      ["minecraft:netherite_scrap", 4],
      ["minecraft:blaze_rod", 8],
    ],
    "§cВошёл в Ад (один раз)!"
  );
});

// Heartbeat once per player every 30s check (does not spam)
system.runInterval(() => {
  for (const player of world.getPlayers()) {
    if (player.hasTag("tasty_rewards_heartbeat")) {
      continue;
    }
    player.addTag("tasty_rewards_heartbeat");
    player.sendMessage("§eСкрипт работает");
  }
}, 600); // 30 seconds (20 ticks/sec)

console.warn("Tasty Rewards loaded");
