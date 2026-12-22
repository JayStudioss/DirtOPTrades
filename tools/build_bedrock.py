#!/usr/bin/env python3
"""Generate DirtOPTrades Bedrock behavior and resource pack folders."""
import json
import pathlib
import uuid

BP = pathlib.Path("DirtOPTrades_BP")
RP = pathlib.Path("DirtOPTrades_RP")
TRADING = BP / "trading" / "economy_trades"
SCRIPTS = BP / "scripts"
TRADING.mkdir(parents=True, exist_ok=True)
SCRIPTS.mkdir(parents=True, exist_ok=True)
RP.mkdir(parents=True, exist_ok=True)


def stable_uuid(name):
    return str(uuid.uuid5(uuid.NAMESPACE_DNS, "jaystudioss.dirtoptrades." + name))


PACK_VERSION = [1, 0, 6]
MIN_ENGINE_VERSION = [1, 21, 0]

bp_manifest = {
    "format_version": 2,
    "metadata": {"product_type": "addon"},
    "header": {
        "name": "DirtOPTrades BP",
        "description": "Trocas super OP de villagers usando terra.",
        "uuid": stable_uuid("bp.header"),
        "version": PACK_VERSION,
        "min_engine_version": MIN_ENGINE_VERSION,
    },
    "modules": [{
        "type": "data",
        "uuid": stable_uuid("bp.module"),
        "version": PACK_VERSION,
    }, {
        "type": "script",
        "language": "javascript",
        "uuid": stable_uuid("bp.script"),
        "version": PACK_VERSION,
        "entry": "scripts/main.js",
    }],
    "dependencies": [{
        "module_name": "@minecraft/server",
        "version": "1.17.0",
    }],
}
rp_manifest = {
    "format_version": 2,
    "metadata": {"product_type": "addon"},
    "header": {
        "name": "DirtOPTrades RP",
        "description": "Resource Pack complementar do DirtOPTrades (sem recursos visuais próprios).",
        "uuid": stable_uuid("rp.header"),
        "version": PACK_VERSION,
        "min_engine_version": MIN_ENGINE_VERSION,
    },
    "modules": [{
        "type": "resources",
        "uuid": stable_uuid("rp.module"),
        "version": PACK_VERSION,
    }],
}
(BP / "manifest.json").write_text(json.dumps(bp_manifest, indent=2), encoding="utf-8")
(RP / "manifest.json").write_text(json.dumps(rp_manifest, indent=2), encoding="utf-8")

(SCRIPTS / "main.js").write_text("""import { world, system, EquipmentSlot } from "@minecraft/server";

const EFFECTS = {
  sword: { slot: EquipmentSlot.Mainhand, item: "minecraft:netherite_sword", effects: [["strength", 2]] },
  pickaxe: { slot: EquipmentSlot.Mainhand, item: "minecraft:netherite_pickaxe", effects: [["haste", 3]] },
  helmet: { slot: EquipmentSlot.Head, item: "minecraft:netherite_helmet", effects: [["water_breathing", 0], ["conduit_power", 0]] },
  chestplate: { slot: EquipmentSlot.Chest, item: "minecraft:netherite_chestplate", effects: [["resistance", 1]] },
  leggings: { slot: EquipmentSlot.Legs, item: "minecraft:netherite_leggings", effects: [["speed", 1]] },
  boots: { slot: EquipmentSlot.Feet, item: "minecraft:netherite_boots", effects: [["slow_falling", 0], ["jump_boost", 1]] },
};

function equipped(player, slot, itemId) {
  try {
    const equipment = player.getComponent("minecraft:equippable");
    const stack = equipment?.getEquipment(slot);
    return stack?.typeId === itemId;
  } catch {
    return false;
  }
}

system.runInterval(() => {
  for (const player of world.getAllPlayers()) {
    for (const gear of Object.values(EFFECTS)) {
      if (!equipped(player, gear.slot, gear.item)) continue;
      for (const [effect, amplifier] of gear.effects) {
        try {
          player.addEffect(effect, 50, { amplifier, showParticles: false });
        } catch {}
      }
    }
  }
}, 20);
""", encoding="utf-8")

tier_trades = [
    # Nivel 1: recursos valiosos e materiais de construcao.
    [
        ("minecraft:diamond", 64), ("minecraft:emerald", 64),
        ("minecraft:gold_ingot", 64), ("minecraft:iron_block", 32),
        ("minecraft:lapis_lazuli", 64), ("minecraft:redstone", 64),
        ("minecraft:experience_bottle", 64), ("minecraft:obsidian", 64),
    ],
    # Nivel 2: itens raros do Nether e sobrevivencia.
    [
        ("minecraft:netherite_ingot", 4), ("minecraft:enchanted_golden_apple", 16),
        ("minecraft:totem_of_undying", 8), ("minecraft:ancient_debris", 32),
        ("minecraft:netherite_scrap", 32), ("minecraft:gold_block", 64),
        ("minecraft:diamond_block", 16), ("minecraft:ender_pearl", 64),
    ],
    # Nivel 3: mobilidade, Trial Chambers e combate.
    [
        ("minecraft:elytra", 1), ("minecraft:shulker_box", 16),
        ("minecraft:trident", 1), ("minecraft:mace", 1),
        ("minecraft:wind_charge", 64), ("minecraft:breeze_rod", 32),
        ("minecraft:enchanted_book", 1), ("minecraft:ominous_trial_key", 16),
    ],
    # Nivel 4: itens de estruturas e progressao avancada.
    [
        ("minecraft:beacon", 8), ("minecraft:dragon_egg", 1),
        ("minecraft:nether_star", 32), ("minecraft:heavy_core", 8),
        ("minecraft:heart_of_the_sea", 16), ("minecraft:ominous_bottle", 16),
        ("minecraft:enchanted_golden_apple", 64), ("minecraft:totem_of_undying", 32),
    ],
    # Nivel 5: equipamentos de netherite com encantamentos especificos.
    [
        ("minecraft:netherite_sword", 1), ("minecraft:netherite_pickaxe", 1),
        ("minecraft:netherite_helmet", 1), ("minecraft:netherite_chestplate", 1),
        ("minecraft:netherite_leggings", 1), ("minecraft:netherite_boots", 1),
        ("minecraft:netherite_axe", 1), ("minecraft:bow", 1),
        ("minecraft:enchanted_book", 1, [{"id": "fortune", "level": 3}]),
        ("minecraft:enchanted_book", 1, [{"id": "sharpness", "level": 5}]),
        ("minecraft:enchanted_book", 1, [{"id": "unbreaking", "level": 3}]),
        ("minecraft:enchanted_book", 1, [{"id": "respiration", "level": 3}]),
    ],
]
# Encantamentos especificos no limite suportado pelo Bedrock vanilla.
# O jogo nao permite ultrapassar os niveis maximos hard-coded.
gear_enchants = {
    "minecraft:netherite_sword": [
        {"id": "sharpness", "level": 5}, {"id": "looting", "level": 3},
        {"id": "fire_aspect", "level": 2}, {"id": "knockback", "level": 2},
        {"id": "unbreaking", "level": 3}, {"id": "mending", "level": 1},
    ],
    "minecraft:netherite_pickaxe": [
        {"id": "efficiency", "level": 5}, {"id": "fortune", "level": 3},
        {"id": "unbreaking", "level": 3}, {"id": "mending", "level": 1},
    ],
    "minecraft:netherite_helmet": [
        {"id": "protection", "level": 4}, {"id": "respiration", "level": 3},
        {"id": "aqua_affinity", "level": 1}, {"id": "thorns", "level": 3},
        {"id": "unbreaking", "level": 3}, {"id": "mending", "level": 1},
    ],
    "minecraft:netherite_chestplate": [
        {"id": "protection", "level": 4}, {"id": "thorns", "level": 3},
        {"id": "unbreaking", "level": 3}, {"id": "mending", "level": 1},
    ],
    "minecraft:netherite_leggings": [
        {"id": "protection", "level": 4}, {"id": "swift_sneak", "level": 3},
        {"id": "thorns", "level": 3}, {"id": "unbreaking", "level": 3},
        {"id": "mending", "level": 1},
    ],
    "minecraft:netherite_boots": [
        {"id": "protection", "level": 4}, {"id": "feather_falling", "level": 4},
        {"id": "depth_strider", "level": 3}, {"id": "soul_speed", "level": 3},
        {"id": "thorns", "level": 3}, {"id": "unbreaking", "level": 3},
        {"id": "mending", "level": 1},
    ],
    "minecraft:netherite_axe": [
        {"id": "sharpness", "level": 5}, {"id": "efficiency", "level": 5},
        {"id": "fortune", "level": 3}, {"id": "unbreaking", "level": 3},
        {"id": "mending", "level": 1},
    ],
    "minecraft:bow": [
        {"id": "power", "level": 5}, {"id": "flame", "level": 1},
        {"id": "punch", "level": 2}, {"id": "infinity", "level": 1},
        {"id": "unbreaking", "level": 3},
    ],
}
professions = [
    "armorer", "butcher", "cartographer", "cleric", "farmer", "fisherman",
    "fletcher", "leather_worker", "librarian", "shepherd", "tool_smith",
    "weapon_smith", "stone_mason", "wandering_trader",
]
tier_xp = [0, 10, 70, 150, 250]


def make_trade(item, count, custom_enchants=None):
    given = {"item": item, "quantity": count}
    if custom_enchants:
        given["functions"] = [{
            "function": "specific_enchants",
            "enchants": custom_enchants,
        }]
    elif item in gear_enchants:
        given["functions"] = [{
            "function": "specific_enchants",
            "enchants": gear_enchants[item],
        }]
    elif item == "minecraft:enchanted_book":
        given["functions"] = [{
            "function": "enchant_with_levels",
            "treasure": True,
            "levels": {"min": 80, "max": 120},
        }]
    return {
        "wants": [{"item": "minecraft:dirt", "quantity": 1}],
        "gives": [given],
        "max_uses": 999999,
        "trader_exp": 10,
        "reward_exp": False,
    }


for profession in professions:
    tiers = []
    for index, items in enumerate(tier_trades):
        offers = [
            make_trade(offer[0], offer[1], offer[2] if len(offer) > 2 else None)
            for offer in items
        ]
        tiers.append({
            "total_exp_required": tier_xp[index],
            "groups": [{
                "num_to_select": len(offers),
                "trades": offers,
            }],
        })
    table = {"tiers": tiers}
    path = TRADING / f"{profession}_trades.json"
    path.write_text(json.dumps(table, indent=2), encoding="utf-8")
    # Catch malformed output before it reaches the downloadable artifact.
    json.loads(path.read_text(encoding="utf-8"))

(BP / "README.txt").write_text(
    "DirtOPTrades BP — Minecraft Bedrock\\n\\n"
    "Ative este Behavior Pack nas configurações do mundo.\\n"
    "Cada villager oferece itens por níveis: 1 terra por item. "
    "As trocas ficam disponíveis sem esgotar e dão 10 XP ao villager. "
    "Os níveis seguintes exigem 10, 70, 150 e 250 XP acumulados. "
    "Inclui equipamentos de Netherite com encantamentos vanilla e efeitos extras ao equipar: "
    "força com espada, pressa com picareta, respiração aquática com capacete, resistência com peitoral, "
    "velocidade com calças e queda lenta/salto com botas. Fortuna extra não é simulada; "
    "os níveis de encantamento acima do máximo vanilla continuam indisponíveis. "
    "O módulo Script API pode afetar conquistas; teste primeiro em uma cópia do mundo. "
    "Teste com villagers novos: os que já tinham ofertas podem manter as trocas antigas. "
    "Em Bedrock 26.52 ou mais recente, metadata product_type=addon pode manter conquistas em addons externos. "
    "Mundos que ja tiveram conquistas desativadas podem precisar de um mundo novo; o jogo nao reativa isso automaticamente.\\n",
    encoding="utf-8",
)
(RP / "README.txt").write_text(
    "DirtOPTrades RP — pack complementar vazio.\n"
    "O addon não possui texturas ou modelos personalizados; as trocas funcionam pelo BP.\n",
    encoding="utf-8",
)
print(f"Generated BP with {len(professions)} trade tables and companion RP folder.")
