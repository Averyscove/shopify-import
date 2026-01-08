import OpenAI from 'openai';
import { CONFIG } from '../config/env';
import { logger } from '../utils/logger';

export const openai = new OpenAI({
    apiKey: CONFIG.OPENROUTER.API_KEY,
    baseURL: CONFIG.OPENROUTER.BASE_URL,
});

export async function verifyOpenAIConnection() {
    try {
        const completion = await openai.chat.completions.create({
            messages: [{ role: 'user', content: 'Hello' }],
            model: 'openai/gpt-4o-mini', // OpenRouter model ID
        });
        logger.info('OpenRouter connection verified. Response:', completion.choices[0].message.content);
        return true;
    } catch (error) {
        logger.error('Failed to connect to OpenRouter:', error);
        return false;
    }
}
