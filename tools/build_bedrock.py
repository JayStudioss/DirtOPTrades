#!/usr/bin/env python3
"""Generate the DirtOPTrades Bedrock behavior pack."""
import json
import pathlib
import uuid

ROOT = pathlib.Path("DirtOPTrades_BP")
TRADING = ROOT / "trading" / "economy_trades"
TRADING.mkdir(parents=True, exist_ok=True)

manifest = {
    "format_version": 2,
    "header": {
        "name": "DirtOPTrades",
        "description": "Trocas super OP de villagers usando terra.",
        "uuid": str(uuid.uuid5(uuid.NAMESPACE_DNS, "jaystudioss.dirtoptrades.header")),
        "version": [1, 0, 0],
        "min_engine_version": [1, 21, 0]
    },
    "modules": [{
        "type": "data",
        "uuid": str(uuid.uuid5(uuid.NAMESPACE_DNS, "jaystudioss.dirtoptrades.module")),
        "version": [1, 0, 0]
    }]
}
(ROOT / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")

tier_trades = [
    [("minecraft:diamond", 64), ("minecraft:emerald", 64), ("minecraft:gold_ingot", 64)],
    [("minecraft:netherite_ingot", 1), ("minecraft:enchanted_golden_apple", 16), ("minecraft:totem_of_undying", 4)],
    [("minecraft:elytra", 1), ("minecraft:shulker_box", 16), ("minecraft:trident", 1)],
    [("minecraft:beacon", 4), ("minecraft:dragon_egg", 1), ("minecraft:nether_star", 16)],
    [("minecraft:enchanted_book", 1), ("minecraft:netherite_block", 16), ("minecraft:diamond_block", 64)]
]
professions = [
    "armorer", "butcher", "cartographer", "cleric", "farmer", "fisherman",
    "fletcher", "leather_worker", "librarian", "shepherd", "tool_smith",
    "weapon_smith", "stone_mason", "wandering_trader"
]

def make_trade(item, count):
    given = {"item": item, "quantity": count}
    if item == "minecraft:enchanted_book":
        given["functions"] = [{
            "function": "enchant_with_levels",
            "treasure": True,
            "levels": {"min": 80, "max": 120}
        }]
    return {
        "wants": [{"item": "minecraft:dirt", "quantity": 1}],
        "gives": [given],
        "max_uses": -1,
        "trader_exp": 0,
        "reward_exp": False
    }

for profession in professions:
    tiers = []
    for index, items in enumerate(tier_trades):
        tiers.append({
            "total_exp_required": [0, 10, 70, 150, 250][index],
            "trades": [make_trade(item, count) for item, count in items]
        })
    (TRADING / f"{profession}_trades.json").write_text(
        json.dumps({"tiers": tiers}, indent=2), encoding="utf-8"
    )

(ROOT / "README.txt").write_text(
    "DirtOPTrades — Minecraft Bedrock\n\n"
    "Ative este Behavior Pack nas configurações do mundo.\n"
    "Cada villager oferece trocas de 1 dirt por itens OP, desbloqueadas conforme "
    "ele sobe de nível. As ofertas não acabam.\n"
    "O livro encantado usa enchant_with_levels (nível 80–120, tesouros habilitados); "
    "os encantamentos são aleatórios e isso não garante Fortuna X ou Durabilidade XII.\n"
    "Teste com villagers novos: os que já tinham ofertas podem manter as trocas antigas.\n",
    encoding="utf-8"
)
print(f"Generated {len(professions)} trade tables.")
