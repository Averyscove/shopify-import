import { createAdminApiClient } from '@shopify/admin-api-client';
import { CONFIG } from '../config/env';
import { logger } from '../utils/logger';

export const shopifyClient = createAdminApiClient({
    storeDomain: CONFIG.SHOPIFY.SHOP_URL,
    apiVersion: '2024-10', // Use recent stable version
    accessToken: CONFIG.SHOPIFY.ACCESS_TOKEN,
});

export async function verifyShopifyConnection() {
    const query = `
    query {
      shop {
        name
        myshopifyDomain
      }
    }
  `;

    try {
        const { data, errors } = await shopifyClient.request(query);
        if (errors) {
            throw new Error(JSON.stringify(errors));
        }
        logger.info('Shopify connection verified:', data?.shop);
        return true;
    } catch (error) {
        logger.error('Failed to connect to Shopify:', error);
        return false;
    }
}
