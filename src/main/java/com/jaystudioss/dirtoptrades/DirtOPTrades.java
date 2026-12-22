package com.jaystudioss.dirtoptrades;

import net.fabricmc.api.ModInitializer;

public class DirtOPTrades implements ModInitializer {
    @Override
    public void onInitialize() {
        // Villager offers are added by MerchantEntityMixin so they are guaranteed
        // to appear for both existing and newly created villagers.
    }
}
