package com.jaystudioss.dirtoptrades;

import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.object.builder.v1.trade.TradeOfferHelper;
import net.minecraft.item.Item;
import net.minecraft.item.ItemStack;
import net.minecraft.item.Items;
import net.minecraft.village.TradeOffer;
import net.minecraft.village.VillagerProfession;

public class DirtOPTrades implements ModInitializer {
    private static final VillagerProfession[] PROFESSIONS = {
        VillagerProfession.ARMORER,
        VillagerProfession.BUTCHER,
        VillagerProfession.CARTOGRAPHER,
        VillagerProfession.CLERIC,
        VillagerProfession.FARMER,
        VillagerProfession.FISHERMAN,
        VillagerProfession.FLETCHER,
        VillagerProfession.LEATHERWORKER,
        VillagerProfession.LIBRARIAN,
        VillagerProfession.MASON,
        VillagerProfession.SHEPHERD,
        VillagerProfession.TOOLSMITH,
        VillagerProfession.WEAPONSMITH
    };

    @Override
    public void onInitialize() {
        for (VillagerProfession profession : PROFESSIONS) {
            for (int level = 1; level <= 5; level++) {
                TradeOfferHelper.registerVillagerOffers(profession, level, factories -> {
                    factories.add((entity, random) -> offer(Items.DIAMOND, 64, 16));
                    factories.add((entity, random) -> offer(Items.NETHERITE_INGOT, 64, 4));
                    factories.add((entity, random) -> offer(Items.ELYTRA, 1, 2));
                    factories.add((entity, random) -> offer(Items.TOTEM_OF_UNDYING, 1, 4));
                });
            }
        }
    }

    private static TradeOffer offer(Item item, int count, int maxUses) {
        return new TradeOffer(
            new ItemStack(Items.DIRT, 1),
            new ItemStack(item, count),
            maxUses,
            10,
            0.0F
        );
    }
}
