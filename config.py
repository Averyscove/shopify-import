import os
from dotenv import load_dotenv

# Load .env from current directory
load_dotenv()

class Config:
    SHOPIFY_SHOP_URL = os.getenv('SHOPIFY_SHOP_URL')
    SHOPIFY_ACCESS_TOKEN = os.getenv('SHOPIFY_ACCESS_TOKEN')
    OPENROUTER_API_KEY = os.getenv('OPENROUTER_API_KEY')
    OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"

    @staticmethod
    def validate():
        missing = []
        if not Config.SHOPIFY_SHOP_URL: missing.append('SHOPIFY_SHOP_URL')
        if not Config.SHOPIFY_ACCESS_TOKEN: missing.append('SHOPIFY_ACCESS_TOKEN')
        if not Config.OPENROUTER_API_KEY: missing.append('OPENROUTER_API_KEY')
        
        if missing:
            raise ValueError(f"Missing environment variables: {', '.join(missing)}")
