from openai import OpenAI
from config import Config
import json

class AIClassifier:
    def __init__(self):
        self.client = OpenAI(
            base_url=Config.OPENROUTER_BASE_URL,
            api_key=Config.OPENROUTER_API_KEY,
        )
        self.model = "openai/gpt-4o-2024-08-06" # Supports Structured Outputs

    def classify_product(self, product_data, schema, image_url=None):
        """
        Classifies a product using Structured Outputs (Multimodal).
        product_data: dict containing title, description, options
        schema: dict (JSON Schema)
        image_url: str (Optional) URL of the first product image
        """
        
        text_prompt = f"""
        You are an expert e-commerce merchandiser. Classify this product into the correct taxonomy.
                - Analyze the product title, description, and image (if available).
            - Classify it strictly into the given taxonomy.
            - Extract "googleAgeGroup" (newborn, infant, toddler, kids, adult).
            - Extract "googlePattern" (e.g. Solid, Striped) and "productHighlight" (short feature).
            - For "seasons": Default to "All" unless the item is EXCLUSIVELY for a specific season (e.g. "Winter Hat", "Swimsuit"). A wool pant is "All".
        
        Product Title: {product_data.get('title')}
        Product Type: {product_data.get('productType')}
        Options: {product_data.get('options')}
        Description: {product_data.get('description')}
        
        Rules:
        1. FIRST, think step-by-step in the "reasoning" field. Explain WHY the product fits a specific Department and Category.
        2. ALWAYS pick the closest match from the enums using the newly added "Footwear" and others.
        3. ONLY use "Other" if the product absolutely cannot fit any existing category. It must be completely different.
        4. IF you choose "Other", you MUST provide a "newCategorySuggestion". But try hard to fit into existing ones first.
        5. Infer the Department, Gender, Season and other fields based on the title, description and IMAGE (if provided).
        6. For Seasons: Choose "All" if it's usable year-round (e.g. Jeans, Indoor Decor). Otherwise pick the most relevant season.
        7. For Gender: STRICTLY "Men" or "Women". If it looks Unisex, pick the one it likely appeals to more or defaults to "Men" for neutral items.
        8. Extract "Age Group" (adult/kids/etc), "Pattern" (Solid/Striped/etc), and a short "Product Highlight".
        
        Tips:
        - "Necklace", "Ring", "Bracelet", "Earrings" MUST be Department: "Accessories", Category: "Jewelry".
        - "Watch" MUST be Department: "Accessories", Category: "Watches".
        - "Hat", "Cap", "Beanie" MUST be Department: "Accessories", Category: "Hats & Headwear".
        - If an item is hard to categorize, look at the visual style in the image to decide.
        
        Tips:
        - "Necklace", "Ring", "Bracelet", "Earrings" MUST be Department: "Accessories", Category: "Jewelry".
        - "Watch" MUST be Department: "Accessories", Category: "Watches".
        - "Hat", "Cap", "Beanie" MUST be Department: "Accessories", Category: "Hats & Headwear".
        """
        
        messages = [
            {"role": "system", "content": "You are a helpful assistant that outputs strict JSON."},
            {"role": "user", "content": [
                {"type": "text", "text": text_prompt}
            ]}
        ]
        
        if image_url:
            messages[0]["content"] += " You also have access to the product image to help with classification."
            messages[1]["content"].append({
                "type": "image_url",
                "image_url": {"url": image_url}
            })

        try:
            completion = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                response_format={
                    "type": "json_schema",
                    "json_schema": {
                        "name": "product_classification",
                        "strict": True,
                        "schema": schema
                    }
                }
            )
            
            content = completion.choices[0].message.content
            return json.loads(content)
            
        except Exception as e:
            print(f"❌ AI Classification Failed: {e}")
            return None
