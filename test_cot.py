from modules.openai_client import AIClassifier
from modules.taxonomy import PRODUCT_SCHEMA
import json

def test():
    ai = AIClassifier()
    
    # Test Product: A tricky necklace that might be misclassified
    product = {
        "title": "Golden Charm Necklace",
        "productType": "Jewelry",
        "options": ["Gold", "Silver"],
        "description": "A beautiful chain with a golden charm."
    }
    
    print("🚀 Testing Classification with CoT...")
    result = ai.classify_product(product, PRODUCT_SCHEMA)
    
    if result:
        print("\n✅ Result:")
        print(json.dumps(result, indent=2))
        
        if "reasoning" in result:
            print("\n🧠 Reasoning Found:")
            print(result['reasoning'])
        else:
            print("\n❌ NO Reasoning Found!")
            
        if result.get('department') == 'Accessories' and result.get('accessoriesCategory') == 'Jewelry':
             print("\n✅ Classification Looks Correct!")
        else:
             print("\n⚠️ Classification Might be OFF!")

if __name__ == "__main__":
    test()
