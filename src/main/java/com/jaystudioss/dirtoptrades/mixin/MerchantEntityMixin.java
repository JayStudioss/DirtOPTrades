package com.jaystudioss.dirtoptrades.mixin;

import net.minecraft.entity.passive.MerchantEntity;
import net.minecraft.entity.passive.VillagerEntity;
import net.minecraft.item.Item;
import net.minecraft.item.ItemStack;
import net.minecraft.item.Items;
import net.minecraft.village.TradeOffer;
import net.minecraft.village.TradeOfferList;
import net.minecraft.village.VillagerProfession;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

@Mixin(MerchantEntity.class)
public abstract class MerchantEntityMixin {
    @Inject(method = "getOffers", at = @At("RETURN"))
    private void dirtoptrades$addGuaranteedTrades(CallbackInfoReturnable<TradeOfferList> cir) {
        if (!((Object) this instanceof VillagerEntity villager)) {
            return;
        }

        if (villager.getVillagerData().getProfession() == VillagerProfession.NONE) {
            return;
        }

        TradeOfferList offers = cir.getReturnValue();
        if (offers == null) {
            return;
        }

        addIfMissing(offers, Items.DIAMOND, 64, 16);
        addIfMissing(offers, Items.NETHERITE_INGOT, 64, 4);
        addIfMissing(offers, Items.ELYTRA, 1, 2);
        addIfMissing(offers, Items.TOTEM_OF_UNDYING, 1, 4);
    }

    private static void addIfMissing(TradeOfferList offers, Item result, int count, int maxUses) {
        for (TradeOffer offer : offers) {
            if (offer.getOriginalFirstBuyItem().isOf(Items.DIRT)
                    && offer.getSellItem().isOf(result)) {
                return;
            }
        }

        offers.add(new TradeOffer(
            new ItemStack(Items.DIRT, 1),
            new ItemStack(result, count),
            maxUses,
            10,
            0.0F
        ));
    }
}
