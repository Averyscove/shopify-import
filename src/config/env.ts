import dotenv from 'dotenv';
import path from 'path';

// Load .env from project root
dotenv.config({ path: path.resolve(__dirname, '../../.env') });

export const CONFIG = {
    SHOPIFY: {
        SHOP_URL: process.env.SHOPIFY_SHOP_URL || '',
        ACCESS_TOKEN: process.env.SHOPIFY_ACCESS_TOKEN || '',
    },
    OPENROUTER: {
        API_KEY: process.env.OPENROUTER_API_KEY || '',
        BASE_URL: 'https://openrouter.ai/api/v1',
    },
};

export function validateConfig() {
    const missing = [];
    if (!CONFIG.SHOPIFY.SHOP_URL) missing.push('SHOPIFY_SHOP_URL');
    if (!CONFIG.SHOPIFY.ACCESS_TOKEN) missing.push('SHOPIFY_ACCESS_TOKEN');
    if (!CONFIG.OPENROUTER.API_KEY) missing.push('OPENROUTER_API_KEY');

    if (missing.length > 0) {
        throw new Error(`Missing environment variables: ${missing.join(', ')}`);
    }
}
