import { world, system, ItemStack } from "@minecraft/server";

function giveReward(player, items, message) {
  for (const [id, count] of items) {
    try {
      player.dimension.spawnItem(new ItemStack(id, count), player.location);
    } catch (e) {
      console.warn("Tasty Rewards spawnItem error: " + e);
    }
  }
  if (message) player.sendMessage(message);
}

/** Grant once via player tag. Returns true if newly granted. */
function grantOnce(player, tag, items, message) {
  if (player.hasTag(tag)) return false;
  player.addTag(tag);
  giveReward(player, items, message);
  return true;
}

// ~214 one-time achievements (player tags survive rejoin)
const BREAK_REWARDS = {
  "minecraft:oak_log": { tag: "tr_b_oak_log", msg: "§a★ Дубовое бревно (один раз)!", items: [["minecraft:apple", 8], ["minecraft:bread", 8]] },
  "minecraft:birch_log": { tag: "tr_b_birch_log", msg: "§a★ Берёзовое бревно (один раз)!", items: [["minecraft:apple", 8], ["minecraft:stick", 16]] },
  "minecraft:spruce_log": { tag: "tr_b_spruce_log", msg: "§a★ Еловое бревно (один раз)!", items: [["minecraft:bread", 8], ["minecraft:stick", 16]] },
  "minecraft:jungle_log": { tag: "tr_b_jungle_log", msg: "§a★ Тропическое бревно (один раз)!", items: [["minecraft:cocoa_beans", 8], ["minecraft:bread", 8]] },
  "minecraft:acacia_log": { tag: "tr_b_acacia_log", msg: "§a★ Акациевое бревно (один раз)!", items: [["minecraft:orange_dye", 4], ["minecraft:bread", 8]] },
  "minecraft:dark_oak_log": { tag: "tr_b_dark_oak_log", msg: "§a★ Тёмнодубовое бревно (один раз)!", items: [["minecraft:apple", 16], ["minecraft:bread", 8]] },
  "minecraft:mangrove_log": { tag: "tr_b_mangrove_log", msg: "§a★ Мангровое бревно (один раз)!", items: [["minecraft:mud", 8], ["minecraft:bread", 8]] },
  "minecraft:cherry_log": { tag: "tr_b_cherry_log", msg: "§a★ Вишнёвое бревно (один раз)!", items: [["minecraft:pink_petals", 8], ["minecraft:bread", 8]] },
  "minecraft:crimson_stem": { tag: "tr_b_crimson_stem", msg: "§a★ Багровый стебель (один раз)!", items: [["minecraft:nether_wart", 4], ["minecraft:bread", 8]] },
  "minecraft:warped_stem": { tag: "tr_b_warped_stem", msg: "§a★ Искажённый стебель (один раз)!", items: [["minecraft:warped_fungus", 4], ["minecraft:bread", 8]] },
  "minecraft:stone": { tag: "tr_b_stone", msg: "§a★ Камень (один раз)!", items: [["minecraft:iron_ingot", 4], ["minecraft:coal", 16]] },
  "minecraft:cobblestone": { tag: "tr_b_cobblestone", msg: "§a★ Булыжник (один раз)!", items: [["minecraft:iron_ingot", 2], ["minecraft:coal", 8]] },
  "minecraft:deepslate": { tag: "tr_b_deepslate", msg: "§a★ Глубинный сланец (один раз)!", items: [["minecraft:iron_ingot", 4], ["minecraft:coal", 16]] },
  "minecraft:cobbled_deepslate": { tag: "tr_b_cobbled_deepslate", msg: "§a★ Колотый глубинный сланец (один раз)!", items: [["minecraft:iron_ingot", 2], ["minecraft:coal", 8]] },
  "minecraft:granite": { tag: "tr_b_granite", msg: "§a★ Гранит (один раз)!", items: [["minecraft:iron_ingot", 2], ["minecraft:stone", 16]] },
  "minecraft:diorite": { tag: "tr_b_diorite", msg: "§a★ Диорит (один раз)!", items: [["minecraft:iron_ingot", 2], ["minecraft:stone", 16]] },
  "minecraft:andesite": { tag: "tr_b_andesite", msg: "§a★ Андезит (один раз)!", items: [["minecraft:iron_ingot", 2], ["minecraft:stone", 16]] },
  "minecraft:tuff": { tag: "tr_b_tuff", msg: "§a★ Туф (один раз)!", items: [["minecraft:iron_ingot", 2], ["minecraft:coal", 8]] },
  "minecraft:calcite": { tag: "tr_b_calcite", msg: "§a★ Кальцит (один раз)!", items: [["minecraft:bone_meal", 8], ["minecraft:stone", 8]] },
  "minecraft:blackstone": { tag: "tr_b_blackstone", msg: "§a★ Чернит (один раз)!", items: [["minecraft:gold_nugget", 16], ["minecraft:coal", 8]] },
  "minecraft:basalt": { tag: "tr_b_basalt", msg: "§a★ Базальт (один раз)!", items: [["minecraft:coal", 16], ["minecraft:iron_ingot", 2]] },
  "minecraft:netherrack": { tag: "tr_b_netherrack", msg: "§a★ Адский камень (один раз)!", items: [["minecraft:gold_nugget", 8], ["minecraft:coal", 8]] },
  "minecraft:end_stone": { tag: "tr_b_end_stone", msg: "§a★ Эндерняк (один раз)!", items: [["minecraft:ender_pearl", 2], ["minecraft:iron_ingot", 4]] },
  "minecraft:obsidian": { tag: "tr_b_obsidian", msg: "§a★ Обсидиан (один раз)!", items: [["minecraft:diamond", 2], ["minecraft:obsidian", 4]] },
  "minecraft:crying_obsidian": { tag: "tr_b_crying_obsidian", msg: "§a★ Плачущий обсидиан (один раз)!", items: [["minecraft:diamond", 2], ["minecraft:ghast_tear", 2]] },
  "minecraft:coal_ore": { tag: "tr_b_coal_ore", msg: "§a★ Угольная руда (один раз)!", items: [["minecraft:coal", 32], ["minecraft:torch", 16]] },
  "minecraft:deepslate_coal_ore": { tag: "tr_b_deepslate_coal_ore", msg: "§a★ Глубинная угольная руда (один раз)!", items: [["minecraft:coal", 48], ["minecraft:torch", 16]] },
  "minecraft:copper_ore": { tag: "tr_b_copper_ore", msg: "§a★ Медная руда (один раз)!", items: [["minecraft:raw_copper", 16], ["minecraft:iron_ingot", 4]] },
  "minecraft:deepslate_copper_ore": { tag: "tr_b_deepslate_copper_ore", msg: "§a★ Глубинная медная руда (один раз)!", items: [["minecraft:raw_copper", 24], ["minecraft:iron_ingot", 4]] },
  "minecraft:iron_ore": { tag: "tr_b_iron_ore", msg: "§a★ Железная руда (один раз)!", items: [["minecraft:iron_ingot", 16], ["minecraft:golden_apple", 2]] },
  "minecraft:deepslate_iron_ore": { tag: "tr_b_deepslate_iron_ore", msg: "§a★ Глубинная железная руда (один раз)!", items: [["minecraft:iron_ingot", 20], ["minecraft:golden_apple", 2]] },
  "minecraft:gold_ore": { tag: "tr_b_gold_ore", msg: "§a★ Золотая руда (один раз)!", items: [["minecraft:gold_ingot", 12], ["minecraft:golden_apple", 2]] },
  "minecraft:deepslate_gold_ore": { tag: "tr_b_deepslate_gold_ore", msg: "§a★ Глубинная золотая руда (один раз)!", items: [["minecraft:gold_ingot", 16], ["minecraft:golden_apple", 2]] },
  "minecraft:redstone_ore": { tag: "tr_b_redstone_ore", msg: "§a★ Редстоуновая руда (один раз)!", items: [["minecraft:redstone", 32], ["minecraft:iron_ingot", 4]] },
  "minecraft:deepslate_redstone_ore": { tag: "tr_b_deepslate_redstone_ore", msg: "§a★ Глубинная редстоуновая руда (один раз)!", items: [["minecraft:redstone", 48], ["minecraft:iron_ingot", 4]] },
  "minecraft:lapis_ore": { tag: "tr_b_lapis_ore", msg: "§a★ Лазуритовая руда (один раз)!", items: [["minecraft:lapis_lazuli", 32], ["minecraft:iron_ingot", 4]] },
  "minecraft:deepslate_lapis_ore": { tag: "tr_b_deepslate_lapis_ore", msg: "§a★ Глубинная лазуритовая руда (один раз)!", items: [["minecraft:lapis_lazuli", 48], ["minecraft:iron_ingot", 4]] },
  "minecraft:diamond_ore": { tag: "tr_b_diamond_ore", msg: "§a★ Алмазная руда (один раз)!", items: [["minecraft:diamond", 12], ["minecraft:enchanted_golden_apple", 1]] },
  "minecraft:deepslate_diamond_ore": { tag: "tr_b_deepslate_diamond_ore", msg: "§a★ Глубинная алмазная руда (один раз)!", items: [["minecraft:diamond", 16], ["minecraft:enchanted_golden_apple", 1]] },
  "minecraft:emerald_ore": { tag: "tr_b_emerald_ore", msg: "§a★ Изумрудная руда (один раз)!", items: [["minecraft:emerald", 12], ["minecraft:diamond", 4]] },
  "minecraft:deepslate_emerald_ore": { tag: "tr_b_deepslate_emerald_ore", msg: "§a★ Глубинная изумрудная руда (один раз)!", items: [["minecraft:emerald", 16], ["minecraft:diamond", 4]] },
  "minecraft:nether_gold_ore": { tag: "tr_b_nether_gold_ore", msg: "§a★ Адская золотая руда (один раз)!", items: [["minecraft:gold_ingot", 16], ["minecraft:gold_nugget", 32]] },
  "minecraft:nether_quartz_ore": { tag: "tr_b_nether_quartz_ore", msg: "§a★ Кварцевая руда (один раз)!", items: [["minecraft:quartz", 32], ["minecraft:gold_ingot", 4]] },
  "minecraft:ancient_debris": { tag: "tr_b_ancient_debris", msg: "§a★ Древний обломок (один раз)!", items: [["minecraft:netherite_scrap", 8], ["minecraft:diamond_block", 4]] },
  "minecraft:dirt": { tag: "tr_b_dirt", msg: "§a★ Земля (один раз)!", items: [["minecraft:bread", 8], ["minecraft:wheat_seeds", 16]] },
  "minecraft:grass_block": { tag: "tr_b_grass_block", msg: "§a★ Дёрн (один раз)!", items: [["minecraft:bread", 8], ["minecraft:wheat_seeds", 16]] },
  "minecraft:sand": { tag: "tr_b_sand", msg: "§a★ Песок (один раз)!", items: [["minecraft:glass", 16], ["minecraft:bread", 4]] },
  "minecraft:gravel": { tag: "tr_b_gravel", msg: "§a★ Гравий (один раз)!", items: [["minecraft:flint", 8], ["minecraft:iron_nugget", 8]] },
  "minecraft:clay": { tag: "tr_b_clay", msg: "§a★ Глина (один раз)!", items: [["minecraft:brick", 16], ["minecraft:bread", 4]] },
  "minecraft:ice": { tag: "tr_b_ice", msg: "§a★ Лёд (один раз)!", items: [["minecraft:packed_ice", 4], ["minecraft:bread", 4]] },
  "minecraft:packed_ice": { tag: "tr_b_packed_ice", msg: "§a★ Плотный лёд (один раз)!", items: [["minecraft:blue_ice", 2], ["minecraft:bread", 4]] },
  "minecraft:magma_block": { tag: "tr_b_magma_block", msg: "§a★ Магма (один раз)!", items: [["minecraft:magma_cream", 4], ["minecraft:coal", 8]] },
  "minecraft:soul_sand": { tag: "tr_b_soul_sand", msg: "§a★ Песок душ (один раз)!", items: [["minecraft:nether_wart", 8], ["minecraft:gold_nugget", 8]] },
  "minecraft:glowstone": { tag: "tr_b_glowstone", msg: "§a★ Светокамень (один раз)!", items: [["minecraft:glowstone_dust", 16], ["minecraft:gold_ingot", 2]] },
  "minecraft:amethyst_block": { tag: "tr_b_amethyst_block", msg: "§a★ Аметист (один раз)!", items: [["minecraft:amethyst_shard", 16], ["minecraft:diamond", 1]] },
  "minecraft:sponge": { tag: "tr_b_sponge", msg: "§a★ Губка (один раз)!", items: [["minecraft:sponge", 4], ["minecraft:diamond", 1]] },
  "minecraft:bookshelf": { tag: "tr_b_bookshelf", msg: "§a★ Книжная полка (один раз)!", items: [["minecraft:book", 8], ["minecraft:experience_bottle", 4]] },
  "minecraft:spawner": { tag: "tr_b_spawner", msg: "§a★ Рассадник (один раз)!", items: [["minecraft:diamond", 8], ["minecraft:iron_ingot", 16]] },
  "minecraft:moss_block": { tag: "tr_b_moss_block", msg: "§a★ Мох (один раз)!", items: [["minecraft:moss_block", 8], ["minecraft:bone_meal", 16]] },
  "minecraft:sculk": { tag: "tr_b_sculk", msg: "§a★ Скалк (один раз)!", items: [["minecraft:echo_shard", 2], ["minecraft:diamond", 2]] },
  "minecraft:sculk_shrieker": { tag: "tr_b_sculk_shrieker", msg: "§a★ Скалк-крикун (один раз)!", items: [["minecraft:echo_shard", 4], ["minecraft:diamond", 4]] },
  "minecraft:bee_nest": { tag: "tr_b_bee_nest", msg: "§a★ Пчелиное гнездо (один раз)!", items: [["minecraft:honeycomb", 8], ["minecraft:honey_bottle", 4]] },
  "minecraft:melon": { tag: "tr_b_melon", msg: "§a★ Арбуз (один раз)!", items: [["minecraft:melon_slice", 16], ["minecraft:bread", 4]] },
  "minecraft:pumpkin": { tag: "tr_b_pumpkin", msg: "§a★ Тыква (один раз)!", items: [["minecraft:pumpkin_pie", 4], ["minecraft:bread", 4]] },
  "minecraft:bamboo": { tag: "tr_b_bamboo", msg: "§a★ Бамбук (один раз)!", items: [["minecraft:bamboo", 32], ["minecraft:stick", 16]] },
  "minecraft:sugar_cane": { tag: "tr_b_sugar_cane", msg: "§a★ Сахарный тростник (один раз)!", items: [["minecraft:sugar", 16], ["minecraft:paper", 16]] },
  "minecraft:cactus": { tag: "tr_b_cactus", msg: "§a★ Кактус (один раз)!", items: [["minecraft:green_dye", 16], ["minecraft:bread", 4]] },
  "minecraft:dragon_egg": { tag: "tr_b_dragon_egg", msg: "§a★ Яйцо дракона (один раз)!", items: [["minecraft:nether_star", 1], ["minecraft:dragon_breath", 4]] },
};

const PLACE_REWARDS = {
  "minecraft:crafting_table": { tag: "tr_p_crafting_table", msg: "§e★ Поставил: Верстак (один раз)!", items: [["minecraft:oak_planks", 32], ["minecraft:stick", 16]] },
  "minecraft:furnace": { tag: "tr_p_furnace", msg: "§e★ Поставил: Печь (один раз)!", items: [["minecraft:coal", 32], ["minecraft:iron_ingot", 4]] },
  "minecraft:blast_furnace": { tag: "tr_p_blast_furnace", msg: "§e★ Поставил: Плавильная печь (один раз)!", items: [["minecraft:iron_ingot", 8], ["minecraft:coal", 32]] },
  "minecraft:smoker": { tag: "tr_p_smoker", msg: "§e★ Поставил: Коптильня (один раз)!", items: [["minecraft:coal", 32], ["minecraft:cooked_beef", 8]] },
  "minecraft:chest": { tag: "tr_p_chest", msg: "§e★ Поставил: Сундук (один раз)!", items: [["minecraft:iron_ingot", 4], ["minecraft:apple", 8]] },
  "minecraft:ender_chest": { tag: "tr_p_ender_chest", msg: "§e★ Поставил: Эндер-сундук (один раз)!", items: [["minecraft:ender_pearl", 8], ["minecraft:obsidian", 8]] },
  "minecraft:barrel": { tag: "tr_p_barrel", msg: "§e★ Поставил: Бочка (один раз)!", items: [["minecraft:apple", 8], ["minecraft:bread", 8]] },
  "minecraft:hopper": { tag: "tr_p_hopper", msg: "§e★ Поставил: Воронка (один раз)!", items: [["minecraft:iron_ingot", 8], ["minecraft:chest", 1]] },
  "minecraft:anvil": { tag: "tr_p_anvil", msg: "§e★ Поставил: Наковальня (один раз)!", items: [["minecraft:iron_ingot", 16], ["minecraft:iron_block", 2]] },
  "minecraft:enchanting_table": { tag: "tr_p_enchanting_table", msg: "§e★ Поставил: Стол зачарований (один раз)!", items: [["minecraft:lapis_lazuli", 32], ["minecraft:book", 8]] },
  "minecraft:brewing_stand": { tag: "tr_p_brewing_stand", msg: "§e★ Поставил: Зельеварка (один раз)!", items: [["minecraft:blaze_powder", 8], ["minecraft:glass_bottle", 8]] },
  "minecraft:smithing_table": { tag: "tr_p_smithing_table", msg: "§e★ Поставил: Кузнечный стол (один раз)!", items: [["minecraft:iron_ingot", 8], ["minecraft:diamond", 2]] },
  "minecraft:grindstone": { tag: "tr_p_grindstone", msg: "§e★ Поставил: Точило (один раз)!", items: [["minecraft:iron_ingot", 4], ["minecraft:stick", 8]] },
  "minecraft:cartography_table": { tag: "tr_p_cartography_table", msg: "§e★ Поставил: Стол картографа (один раз)!", items: [["minecraft:paper", 16], ["minecraft:compass", 1]] },
  "minecraft:composter": { tag: "tr_p_composter", msg: "§e★ Поставил: Компостница (один раз)!", items: [["minecraft:bone_meal", 16], ["minecraft:bread", 8]] },
  "minecraft:lectern": { tag: "tr_p_lectern", msg: "§e★ Поставил: Кафедра (один раз)!", items: [["minecraft:book", 8], ["minecraft:paper", 16]] },
  "minecraft:jukebox": { tag: "tr_p_jukebox", msg: "§e★ Поставил: Проигрыватель (один раз)!", items: [["minecraft:diamond", 2], ["minecraft:music_disc_cat", 1]] },
  "minecraft:piston": { tag: "tr_p_piston", msg: "§e★ Поставил: Поршень (один раз)!", items: [["minecraft:iron_ingot", 8], ["minecraft:redstone", 16]] },
  "minecraft:sticky_piston": { tag: "tr_p_sticky_piston", msg: "§e★ Поставил: Липкий поршень (один раз)!", items: [["minecraft:slime_ball", 8], ["minecraft:redstone", 16]] },
  "minecraft:dispenser": { tag: "tr_p_dispenser", msg: "§e★ Поставил: Раздатчик (один раз)!", items: [["minecraft:bow", 1], ["minecraft:arrow", 32]] },
  "minecraft:observer": { tag: "tr_p_observer", msg: "§e★ Поставил: Наблюдатель (один раз)!", items: [["minecraft:redstone", 16], ["minecraft:quartz", 8]] },
  "minecraft:torch": { tag: "tr_p_torch", msg: "§e★ Поставил: Факел (один раз)!", items: [["minecraft:coal", 16], ["minecraft:stick", 16]] },
  "minecraft:lantern": { tag: "tr_p_lantern", msg: "§e★ Поставил: Фонарь (один раз)!", items: [["minecraft:iron_nugget", 16], ["minecraft:torch", 8]] },
  "minecraft:campfire": { tag: "tr_p_campfire", msg: "§e★ Поставил: Костёр (один раз)!", items: [["minecraft:cooked_beef", 8], ["minecraft:coal", 8]] },
  "__any_bed__": { tag: "tr_p_bed", msg: "§e★ Поставил: Кровать (один раз)!", items: [["minecraft:white_wool", 8], ["minecraft:bread", 8]] },
  "minecraft:oak_door": { tag: "tr_p_oak_door", msg: "§e★ Поставил: Дубовая дверь (один раз)!", items: [["minecraft:iron_ingot", 2], ["minecraft:oak_planks", 16]] },
  "minecraft:iron_door": { tag: "tr_p_iron_door", msg: "§e★ Поставил: Железная дверь (один раз)!", items: [["minecraft:iron_ingot", 8], ["minecraft:redstone", 4]] },
  "minecraft:ladder": { tag: "tr_p_ladder", msg: "§e★ Поставил: Лестница (один раз)!", items: [["minecraft:stick", 32], ["minecraft:bread", 4]] },
  "minecraft:rail": { tag: "tr_p_rail", msg: "§e★ Поставил: Рельсы (один раз)!", items: [["minecraft:iron_ingot", 8], ["minecraft:minecart", 1]] },
  "minecraft:powered_rail": { tag: "tr_p_powered_rail", msg: "§e★ Поставил: Энергорельсы (один раз)!", items: [["minecraft:gold_ingot", 8], ["minecraft:redstone", 8]] },
  "minecraft:tnt": { tag: "tr_p_tnt", msg: "§e★ Поставил: Динамит (один раз)!", items: [["minecraft:gunpowder", 16], ["minecraft:sand", 16]] },
  "minecraft:scaffolding": { tag: "tr_p_scaffolding", msg: "§e★ Поставил: Подмостки (один раз)!", items: [["minecraft:bamboo", 32], ["minecraft:string", 8]] },
  "minecraft:respawn_anchor": { tag: "tr_p_respawn_anchor", msg: "§e★ Поставил: Якорь возрождения (один раз)!", items: [["minecraft:crying_obsidian", 4], ["minecraft:glowstone", 4]] },
  "minecraft:lodestone": { tag: "tr_p_lodestone", msg: "§e★ Поставил: Магнетит (один раз)!", items: [["minecraft:netherite_ingot", 1], ["minecraft:iron_ingot", 8]] },
  "minecraft:beacon": { tag: "tr_p_beacon", msg: "§e★ Поставил: Маяк (поставлен) (один раз)!", items: [["minecraft:diamond_block", 1], ["minecraft:emerald", 8]] },
};

const KILL_REWARDS = {
  "minecraft:zombie": { tag: "tr_k_zombie", msg: "§c★ Убит: Зомби (один раз)!", items: [["minecraft:golden_apple", 1], ["minecraft:rotten_flesh", 16]] },
  "minecraft:husk": { tag: "tr_k_husk", msg: "§c★ Убит: Кадавр (один раз)!", items: [["minecraft:golden_apple", 1], ["minecraft:sand", 16]] },
  "minecraft:drowned": { tag: "tr_k_drowned", msg: "§c★ Убит: Утопленник (один раз)!", items: [["minecraft:copper_ingot", 8], ["minecraft:rotten_flesh", 8]] },
  "minecraft:zombie_villager": { tag: "tr_k_zombie_villager", msg: "§c★ Убит: Зомби-крестьянин (один раз)!", items: [["minecraft:golden_apple", 2], ["minecraft:emerald", 4]] },
  "minecraft:skeleton": { tag: "tr_k_skeleton", msg: "§c★ Убит: Скелет (один раз)!", items: [["minecraft:bone", 16], ["minecraft:arrow", 32]] },
  "minecraft:stray": { tag: "tr_k_stray", msg: "§c★ Убит: Зимогор (один раз)!", items: [["minecraft:bone", 16], ["minecraft:arrow", 32]] },
  "minecraft:wither_skeleton": { tag: "tr_k_wither_skeleton", msg: "§c★ Убит: Скелет-иссушитель (один раз)!", items: [["minecraft:wither_skeleton_skull", 1], ["minecraft:coal", 16]] },
  "minecraft:creeper": { tag: "tr_k_creeper", msg: "§c★ Убит: Крипер (один раз)!", items: [["minecraft:gunpowder", 16], ["minecraft:tnt", 2]] },
  "minecraft:spider": { tag: "tr_k_spider", msg: "§c★ Убит: Паук (один раз)!", items: [["minecraft:string", 16], ["minecraft:spider_eye", 8]] },
  "minecraft:cave_spider": { tag: "tr_k_cave_spider", msg: "§c★ Убит: Пещерный паук (один раз)!", items: [["minecraft:string", 16], ["minecraft:spider_eye", 8]] },
  "minecraft:enderman": { tag: "tr_k_enderman", msg: "§c★ Убит: Эндермен (один раз)!", items: [["minecraft:ender_pearl", 8], ["minecraft:diamond", 2]] },
  "minecraft:slime": { tag: "tr_k_slime", msg: "§c★ Убит: Слизень (один раз)!", items: [["minecraft:slime_ball", 16], ["minecraft:iron_ingot", 2]] },
  "minecraft:magma_cube": { tag: "tr_k_magma_cube", msg: "§c★ Убит: Магмовый куб (один раз)!", items: [["minecraft:magma_cream", 8], ["minecraft:gold_nugget", 16]] },
  "minecraft:blaze": { tag: "tr_k_blaze", msg: "§c★ Убит: Ифрит (один раз)!", items: [["minecraft:blaze_rod", 8], ["minecraft:blaze_powder", 8]] },
  "minecraft:ghast": { tag: "tr_k_ghast", msg: "§c★ Убит: Гаст (один раз)!", items: [["minecraft:ghast_tear", 4], ["minecraft:gunpowder", 16]] },
  "minecraft:piglin": { tag: "tr_k_piglin", msg: "§c★ Убит: Пиглин (один раз)!", items: [["minecraft:gold_ingot", 8], ["minecraft:gold_nugget", 16]] },
  "minecraft:piglin_brute": { tag: "tr_k_piglin_brute", msg: "§c★ Убит: Брутальный пиглин (один раз)!", items: [["minecraft:gold_block", 2], ["minecraft:netherite_scrap", 2]] },
  "minecraft:zombified_piglin": { tag: "tr_k_zombified_piglin", msg: "§c★ Убит: Зомби-пиглин (один раз)!", items: [["minecraft:gold_nugget", 32], ["minecraft:golden_sword", 1]] },
  "minecraft:hoglin": { tag: "tr_k_hoglin", msg: "§c★ Убит: Хоглин (один раз)!", items: [["minecraft:porkchop", 16], ["minecraft:leather", 8]] },
  "minecraft:guardian": { tag: "tr_k_guardian", msg: "§c★ Убит: Страж (один раз)!", items: [["minecraft:prismarine_shard", 16], ["minecraft:prismarine_crystals", 8]] },
  "minecraft:elder_guardian": { tag: "tr_k_elder_guardian", msg: "§c★ Убит: Древний страж (один раз)!", items: [["minecraft:prismarine_shard", 32], ["minecraft:wet_sponge", 4]] },
  "minecraft:shulker": { tag: "tr_k_shulker", msg: "§c★ Убит: Шалкер (один раз)!", items: [["minecraft:shulker_shell", 2], ["minecraft:diamond", 2]] },
  "minecraft:phantom": { tag: "tr_k_phantom", msg: "§c★ Убит: Фантом (один раз)!", items: [["minecraft:phantom_membrane", 8], ["minecraft:arrow", 16]] },
  "minecraft:vindicator": { tag: "tr_k_vindicator", msg: "§c★ Убит: Поборник (один раз)!", items: [["minecraft:emerald", 8], ["minecraft:iron_axe", 1]] },
  "minecraft:evoker": { tag: "tr_k_evoker", msg: "§c★ Убит: Заклинатель (один раз)!", items: [["minecraft:totem_of_undying", 1], ["minecraft:emerald", 16]] },
  "minecraft:pillager": { tag: "tr_k_pillager", msg: "§c★ Убит: Разбойник (один раз)!", items: [["minecraft:arrow", 32], ["minecraft:emerald", 4]] },
  "minecraft:ravager": { tag: "tr_k_ravager", msg: "§c★ Убит: Разоритель (один раз)!", items: [["minecraft:saddle", 1], ["minecraft:emerald", 8]] },
  "minecraft:witch": { tag: "tr_k_witch", msg: "§c★ Убит: Ведьма (один раз)!", items: [["minecraft:redstone", 16], ["minecraft:glowstone_dust", 16]] },
  "minecraft:warden": { tag: "tr_k_warden", msg: "§6★ Убит: Хранитель (один раз)!", items: [["minecraft:echo_shard", 8], ["minecraft:diamond_block", 2]] },
  "minecraft:wither": { tag: "tr_k_wither", msg: "§6★ Убит: Иссушитель (один раз)!", items: [["minecraft:nether_star", 2], ["minecraft:soul_sand", 16]] },
  "minecraft:ender_dragon": { tag: "tr_k_ender_dragon", msg: "§6★ Убит: Эндер-дракон (один раз)!", items: [["minecraft:nether_star", 2], ["minecraft:elytra", 1]] },
  "minecraft:iron_golem": { tag: "tr_k_iron_golem", msg: "§c★ Убит: Железный голем (один раз)!", items: [["minecraft:iron_ingot", 32], ["minecraft:poppy", 8]] },
  "minecraft:wolf": { tag: "tr_k_wolf", msg: "§c★ Убит: Волк (один раз)!", items: [["minecraft:bone", 16], ["minecraft:cooked_beef", 8]] },
  "minecraft:horse": { tag: "tr_k_horse", msg: "§c★ Убит: Лошадь (один раз)!", items: [["minecraft:saddle", 1], ["minecraft:golden_carrot", 8]] },
  "minecraft:pig": { tag: "tr_k_pig", msg: "§c★ Убит: Свинья (один раз)!", items: [["minecraft:cooked_porkchop", 16], ["minecraft:carrot", 8]] },
  "minecraft:cow": { tag: "tr_k_cow", msg: "§c★ Убит: Корова (один раз)!", items: [["minecraft:cooked_beef", 16], ["minecraft:leather", 8]] },
  "minecraft:mooshroom": { tag: "tr_k_mooshroom", msg: "§c★ Убит: Грибная корова (один раз)!", items: [["minecraft:red_mushroom", 16], ["minecraft:cooked_beef", 8]] },
  "minecraft:sheep": { tag: "tr_k_sheep", msg: "§c★ Убит: Овца (один раз)!", items: [["minecraft:white_wool", 16], ["minecraft:cooked_mutton", 8]] },
  "minecraft:chicken": { tag: "tr_k_chicken", msg: "§c★ Убит: Курица (один раз)!", items: [["minecraft:cooked_chicken", 16], ["minecraft:feather", 16]] },
  "minecraft:rabbit": { tag: "tr_k_rabbit", msg: "§c★ Убит: Кролик (один раз)!", items: [["minecraft:cooked_rabbit", 8], ["minecraft:rabbit_hide", 8]] },
  "minecraft:fox": { tag: "tr_k_fox", msg: "§c★ Убит: Лиса (один раз)!", items: [["minecraft:sweet_berries", 16], ["minecraft:emerald", 2]] },
  "minecraft:panda": { tag: "tr_k_panda", msg: "§c★ Убит: Панда (один раз)!", items: [["minecraft:bamboo", 32], ["minecraft:cake", 1]] },
  "minecraft:polar_bear": { tag: "tr_k_polar_bear", msg: "§c★ Убит: Белый медведь (один раз)!", items: [["minecraft:cod", 16], ["minecraft:salmon", 16]] },
  "minecraft:goat": { tag: "tr_k_goat", msg: "§c★ Убит: Коза (один раз)!", items: [["minecraft:wheat", 16], ["minecraft:milk_bucket", 1]] },
  "minecraft:squid": { tag: "tr_k_squid", msg: "§c★ Убит: Спрут (один раз)!", items: [["minecraft:ink_sac", 16], ["minecraft:bread", 4]] },
  "minecraft:glow_squid": { tag: "tr_k_glow_squid", msg: "§c★ Убит: Светящийся спрут (один раз)!", items: [["minecraft:glow_ink_sac", 16], ["minecraft:bread", 4]] },
  "minecraft:dolphin": { tag: "tr_k_dolphin", msg: "§c★ Убит: Дельфин (один раз)!", items: [["minecraft:cod", 16], ["minecraft:heart_of_the_sea", 1]] },
  "minecraft:turtle": { tag: "tr_k_turtle", msg: "§c★ Убит: Черепаха (один раз)!", items: [["minecraft:seagrass", 16], ["minecraft:scute", 2]] },
  "minecraft:axolotl": { tag: "tr_k_axolotl", msg: "§c★ Убит: Аксолотль (один раз)!", items: [["minecraft:tropical_fish", 16], ["minecraft:water_bucket", 1]] },
  "minecraft:frog": { tag: "tr_k_frog", msg: "§c★ Убит: Лягушка (один раз)!", items: [["minecraft:slime_ball", 8], ["minecraft:lily_pad", 8]] },
  "minecraft:bee": { tag: "tr_k_bee", msg: "§c★ Убит: Пчела (один раз)!", items: [["minecraft:honeycomb", 8], ["minecraft:honey_bottle", 4]] },
  "minecraft:villager": { tag: "tr_k_villager", msg: "§c★ Убит: Крестьянин (один раз)!", items: [["minecraft:emerald", 8], ["minecraft:bread", 16]] },
  "minecraft:wandering_trader": { tag: "tr_k_wandering_trader", msg: "§c★ Убит: Странствующий торговец (один раз)!", items: [["minecraft:emerald", 16], ["minecraft:lead", 2]] },
  "minecraft:allay": { tag: "tr_k_allay", msg: "§c★ Убит: Тихоня (один раз)!", items: [["minecraft:amethyst_shard", 8], ["minecraft:cookie", 8]] },
  "minecraft:sniffer": { tag: "tr_k_sniffer", msg: "§c★ Убит: Нюхач (один раз)!", items: [["minecraft:torchflower_seeds", 4], ["minecraft:pitcher_pod", 2]] },
  "minecraft:breeze": { tag: "tr_k_breeze", msg: "§c★ Убит: Вихрь (один раз)!", items: [["minecraft:breeze_rod", 4], ["minecraft:wind_charge", 8]] },
};

const GET_REWARDS = {
  "minecraft:diamond": { tag: "tr_g_diamond", msg: "§b★ Получен: Алмаз (один раз)!", items: [["minecraft:diamond", 8], ["minecraft:golden_apple", 2]] },
  "minecraft:iron_ingot": { tag: "tr_g_iron_ingot", msg: "§b★ Получен: Железный слиток (один раз)!", items: [["minecraft:iron_ingot", 8], ["minecraft:iron_pickaxe", 1]] },
  "minecraft:gold_ingot": { tag: "tr_g_gold_ingot", msg: "§b★ Получен: Золотой слиток (один раз)!", items: [["minecraft:gold_ingot", 8], ["minecraft:golden_apple", 2]] },
  "minecraft:copper_ingot": { tag: "tr_g_copper_ingot", msg: "§b★ Получен: Медный слиток (один раз)!", items: [["minecraft:copper_ingot", 16], ["minecraft:lightning_rod", 2]] },
  "minecraft:netherite_ingot": { tag: "tr_g_netherite_ingot", msg: "§b★ Получен: Незеритовый слиток (один раз)!", items: [["minecraft:netherite_scrap", 4], ["minecraft:diamond", 8]] },
  "minecraft:netherite_scrap": { tag: "tr_g_netherite_scrap", msg: "§b★ Получен: Незеритовый лом (один раз)!", items: [["minecraft:gold_ingot", 8], ["minecraft:diamond", 4]] },
  "minecraft:emerald": { tag: "tr_g_emerald", msg: "§b★ Получен: Изумруд (один раз)!", items: [["minecraft:emerald", 8], ["minecraft:diamond", 2]] },
  "minecraft:coal": { tag: "tr_g_coal", msg: "§b★ Получен: Уголь (один раз)!", items: [["minecraft:torch", 32], ["minecraft:coal", 16]] },
  "minecraft:redstone": { tag: "tr_g_redstone", msg: "§b★ Получен: Редстоун (один раз)!", items: [["minecraft:redstone", 32], ["minecraft:redstone_torch", 8]] },
  "minecraft:lapis_lazuli": { tag: "tr_g_lapis_lazuli", msg: "§b★ Получен: Лазурит (один раз)!", items: [["minecraft:lapis_lazuli", 32], ["minecraft:experience_bottle", 4]] },
  "minecraft:quartz": { tag: "tr_g_quartz", msg: "§b★ Получен: Кварц (один раз)!", items: [["minecraft:quartz", 32], ["minecraft:glass", 16]] },
  "minecraft:amethyst_shard": { tag: "tr_g_amethyst_shard", msg: "§b★ Получен: Осколок аметиста (один раз)!", items: [["minecraft:amethyst_shard", 16], ["minecraft:spyglass", 1]] },
  "minecraft:raw_iron": { tag: "tr_g_raw_iron", msg: "§b★ Получен: Сырое железо (один раз)!", items: [["minecraft:coal", 16], ["minecraft:iron_ingot", 4]] },
  "minecraft:raw_gold": { tag: "tr_g_raw_gold", msg: "§b★ Получен: Сырое золото (один раз)!", items: [["minecraft:coal", 16], ["minecraft:gold_ingot", 4]] },
  "minecraft:raw_copper": { tag: "tr_g_raw_copper", msg: "§b★ Получен: Сырая медь (один раз)!", items: [["minecraft:coal", 16], ["minecraft:copper_ingot", 8]] },
  "minecraft:ender_pearl": { tag: "tr_g_ender_pearl", msg: "§b★ Получен: Эндер-жемчуг (один раз)!", items: [["minecraft:ender_pearl", 4], ["minecraft:blaze_powder", 4]] },
  "minecraft:blaze_rod": { tag: "tr_g_blaze_rod", msg: "§b★ Получен: Стержень ифрита (один раз)!", items: [["minecraft:blaze_powder", 8], ["minecraft:gold_ingot", 4]] },
  "minecraft:ghast_tear": { tag: "tr_g_ghast_tear", msg: "§b★ Получен: Слеза гаста (один раз)!", items: [["minecraft:ghast_tear", 2], ["minecraft:gunpowder", 8]] },
  "minecraft:nether_star": { tag: "tr_g_nether_star", msg: "§b★ Получен: Звезда Нижнего мира (один раз)!", items: [["minecraft:diamond_block", 2], ["minecraft:beacon", 1]] },
  "minecraft:elytra": { tag: "tr_g_elytra", msg: "§b★ Получен: Элитры (один раз)!", items: [["minecraft:firework_rocket", 16], ["minecraft:phantom_membrane", 8]] },
  "minecraft:totem_of_undying": { tag: "tr_g_totem_of_undying", msg: "§b★ Получен: Тотем бессмертия (один раз)!", items: [["minecraft:emerald", 16], ["minecraft:golden_apple", 4]] },
  "minecraft:heart_of_the_sea": { tag: "tr_g_heart_of_the_sea", msg: "§b★ Получен: Сердце моря (один раз)!", items: [["minecraft:nautilus_shell", 8], ["minecraft:prismarine_crystals", 8]] },
  "minecraft:trident": { tag: "tr_g_trident", msg: "§b★ Получен: Трезубец (один раз)!", items: [["minecraft:prismarine_crystals", 8], ["minecraft:diamond", 2]] },
  "minecraft:bow": { tag: "tr_g_bow", msg: "§b★ Получен: Лук (один раз)!", items: [["minecraft:arrow", 64], ["minecraft:string", 8]] },
  "minecraft:crossbow": { tag: "tr_g_crossbow", msg: "§b★ Получен: Арбалет (один раз)!", items: [["minecraft:arrow", 64], ["minecraft:iron_ingot", 4]] },
  "minecraft:shield": { tag: "tr_g_shield", msg: "§b★ Получен: Щит (один раз)!", items: [["minecraft:iron_ingot", 8], ["minecraft:oak_planks", 16]] },
  "minecraft:iron_sword": { tag: "tr_g_iron_sword", msg: "§b★ Получен: Железный меч (один раз)!", items: [["minecraft:iron_ingot", 8], ["minecraft:cooked_beef", 8]] },
  "minecraft:diamond_sword": { tag: "tr_g_diamond_sword", msg: "§b★ Получен: Алмазный меч (один раз)!", items: [["minecraft:diamond", 4], ["minecraft:golden_apple", 2]] },
  "minecraft:netherite_sword": { tag: "tr_g_netherite_sword", msg: "§b★ Получен: Незеритовый меч (один раз)!", items: [["minecraft:netherite_scrap", 2], ["minecraft:diamond", 4]] },
  "minecraft:iron_pickaxe": { tag: "tr_g_iron_pickaxe", msg: "§b★ Получен: Железная кирка (один раз)!", items: [["minecraft:iron_ingot", 8], ["minecraft:coal", 16]] },
  "minecraft:diamond_pickaxe": { tag: "tr_g_diamond_pickaxe", msg: "§b★ Получен: Алмазная кирка (один раз)!", items: [["minecraft:diamond", 4], ["minecraft:golden_apple", 2]] },
  "minecraft:netherite_pickaxe": { tag: "tr_g_netherite_pickaxe", msg: "§b★ Получен: Незеритовая кирка (один раз)!", items: [["minecraft:netherite_scrap", 2], ["minecraft:diamond", 4]] },
  "minecraft:iron_axe": { tag: "tr_g_iron_axe", msg: "§b★ Получен: Железный топор (один раз)!", items: [["minecraft:iron_ingot", 8], ["minecraft:oak_log", 16]] },
  "minecraft:diamond_axe": { tag: "tr_g_diamond_axe", msg: "§b★ Получен: Алмазный топор (один раз)!", items: [["minecraft:diamond", 4], ["minecraft:golden_apple", 1]] },
  "minecraft:golden_apple": { tag: "tr_g_golden_apple", msg: "§b★ Получен: Золотое яблоко (один раз)!", items: [["minecraft:golden_apple", 2], ["minecraft:gold_ingot", 8]] },
  "minecraft:enchanted_golden_apple": { tag: "tr_g_enchanted_golden_apple", msg: "§b★ Получен: Зачарованное золотое яблоко (один раз)!", items: [["minecraft:diamond", 8], ["minecraft:gold_block", 2]] },
  "minecraft:bread": { tag: "tr_g_bread", msg: "§b★ Получен: Хлеб (один раз)!", items: [["minecraft:wheat", 32], ["minecraft:bread", 16]] },
  "minecraft:cooked_beef": { tag: "tr_g_cooked_beef", msg: "§b★ Получен: Стейк (один раз)!", items: [["minecraft:cooked_beef", 16], ["minecraft:coal", 8]] },
  "minecraft:cake": { tag: "tr_g_cake", msg: "§b★ Получен: Торт (один раз)!", items: [["minecraft:sugar", 16], ["minecraft:wheat", 16]] },
  "minecraft:honey_bottle": { tag: "tr_g_honey_bottle", msg: "§b★ Получен: Бутылочка мёда (один раз)!", items: [["minecraft:honeycomb", 8], ["minecraft:glass_bottle", 8]] },
  "minecraft:water_bucket": { tag: "tr_g_water_bucket", msg: "§b★ Получен: Ведро воды (один раз)!", items: [["minecraft:glass_bottle", 8], ["minecraft:cod", 4]] },
  "minecraft:lava_bucket": { tag: "tr_g_lava_bucket", msg: "§b★ Получен: Ведро лавы (один раз)!", items: [["minecraft:obsidian", 4], ["minecraft:iron_ingot", 4]] },
  "minecraft:milk_bucket": { tag: "tr_g_milk_bucket", msg: "§b★ Получен: Ведро молока (один раз)!", items: [["minecraft:cake", 1], ["minecraft:bread", 8]] },
  "minecraft:saddle": { tag: "tr_g_saddle", msg: "§b★ Получен: Седло (один раз)!", items: [["minecraft:leather", 16], ["minecraft:iron_ingot", 4]] },
  "minecraft:name_tag": { tag: "tr_g_name_tag", msg: "§b★ Получен: Бирка (один раз)!", items: [["minecraft:paper", 16], ["minecraft:string", 8]] },
  "minecraft:compass": { tag: "tr_g_compass", msg: "§b★ Получен: Компас (один раз)!", items: [["minecraft:redstone", 8], ["minecraft:iron_ingot", 4]] },
  "minecraft:clock": { tag: "tr_g_clock", msg: "§b★ Получен: Часы (один раз)!", items: [["minecraft:gold_ingot", 8], ["minecraft:redstone", 4]] },
  "minecraft:spyglass": { tag: "tr_g_spyglass", msg: "§b★ Получен: Подзорная труба (один раз)!", items: [["minecraft:amethyst_shard", 4], ["minecraft:copper_ingot", 4]] },
  "minecraft:echo_shard": { tag: "tr_g_echo_shard", msg: "§b★ Получен: Осколок эха (один раз)!", items: [["minecraft:echo_shard", 4], ["minecraft:diamond", 2]] },
  "minecraft:enchanted_book": { tag: "tr_g_enchanted_book", msg: "§b★ Получен: Зачарованная книга (один раз)!", items: [["minecraft:experience_bottle", 8], ["minecraft:lapis_lazuli", 16]] },
  "minecraft:experience_bottle": { tag: "tr_g_experience_bottle", msg: "§b★ Получен: Пузырёк опыта (один раз)!", items: [["minecraft:lapis_lazuli", 16], ["minecraft:glass_bottle", 8]] },
};

const DIM_REWARDS = {
  "minecraft:nether": { tag: "tr_d_nether", msg: "§c★ Вошёл в Ад (один раз)!", items: [["minecraft:netherite_scrap", 4], ["minecraft:blaze_rod", 8]] },
  "minecraft:the_end": { tag: "tr_d_end", msg: "§5★ Вошёл в Энд (один раз)!", items: [["minecraft:ender_pearl", 16], ["minecraft:diamond", 8]] },
  "minecraft:overworld": { tag: "tr_d_overworld_return", msg: "§a★ Вернулся в Верхний мир (один раз)!", items: [["minecraft:bread", 16], ["minecraft:torch", 32]] },
};

world.afterEvents.playerSpawn.subscribe((event) => {
  const player = event.player;
  if (player.hasTag("tasty_rewards_joined")) return;
  player.addTag("tasty_rewards_joined");
  player.sendMessage("§6[Tasty Rewards] 214 одноразовых достижений активированы! Ломай, строй, бей мобов, собирай лут.");
});

world.afterEvents.playerBreakBlock.subscribe((event) => {
  const player = event.player;
  const id = event.brokenBlockPermutation.type.id;
  const reward = BREAK_REWARDS[id];
  if (reward) grantOnce(player, reward.tag, reward.items, reward.msg);
});

world.afterEvents.playerPlaceBlock.subscribe((event) => {
  const player = event.player;
  const id = event.block.type.id;
  let reward = PLACE_REWARDS[id];
  if (!reward && id.endsWith("_bed")) reward = PLACE_REWARDS["__any_bed__"];
  if (reward) grantOnce(player, reward.tag, reward.items, reward.msg);
});

world.afterEvents.playerInventoryItemChange.subscribe((event) => {
  const player = event.player;
  const item = event.itemStack;
  if (!item) return;
  const reward = GET_REWARDS[item.typeId];
  if (reward) grantOnce(player, reward.tag, reward.items, reward.msg);
});

world.afterEvents.entityDie.subscribe((event) => {
  const killer = event.damageSource.damagingEntity;
  if (!killer || killer.typeId !== "minecraft:player") return;
  const reward = KILL_REWARDS[event.deadEntity.typeId];
  if (reward) grantOnce(killer, reward.tag, reward.items, reward.msg);
});

world.afterEvents.playerDimensionChange.subscribe((event) => {
  const player = event.player;
  const reward = DIM_REWARDS[event.toDimension.id];
  if (reward) grantOnce(player, reward.tag, reward.items, reward.msg);
});

system.runInterval(() => {
  for (const player of world.getPlayers()) {
    if (player.hasTag("tasty_rewards_heartbeat")) continue;
    player.addTag("tasty_rewards_heartbeat");
    player.sendMessage("§eСкрипт работает");
  }
}, 600);

console.warn("Tasty Rewards loaded");
