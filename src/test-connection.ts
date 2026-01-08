import { validateConfig } from './config/env';
import { verifyShopifyConnection } from './services/shopify';
import { verifyOpenAIConnection } from './services/openai';
import { logger } from './utils/logger';

async function main() {
    try {
        logger.info('Validating configuration...');
        validateConfig();

        logger.info('Testing Shopify API...');
        const shopifyOk = await verifyShopifyConnection();

        logger.info('Testing OpenRouter API...');
        const openaiOk = await verifyOpenAIConnection();

        if (shopifyOk && openaiOk) {
            logger.info('✅ All systems operational!');
        } else {
            logger.error('❌ Some checks failed.');
            process.exit(1);
        }
    } catch (error) {
        logger.error('Initialization failed:', error);
        process.exit(1);
    }
}

main();
