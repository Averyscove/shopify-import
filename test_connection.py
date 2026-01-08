import requests
from openai import OpenAI
from config import Config

def test_shopify():
    print("Testing Shopify Connection...")
    url = f"https://{Config.SHOPIFY_SHOP_URL}/admin/api/2024-10/graphql.json"
    headers = {
        "X-Shopify-Access-Token": Config.SHOPIFY_ACCESS_TOKEN,
        "Content-Type": "application/json"
    }
    query = """
    {
        shop {
            name
            myshopifyDomain
        }
    }
    """
    try:
        response = requests.post(url, json={"query": query}, headers=headers)
        response.raise_for_status()
        data = response.json()
        if "errors" in data:
            print(f"❌ Shopify Error: {data['errors']}")
            return False
        print(f"✅ Shopify Connected: {data['data']['shop']['name']}")
        return True
    except Exception as e:
        print(f"❌ Shopify Failed: {e}")
        return False

def test_openrouter():
    print("Testing OpenRouter Connection...")
    client = OpenAI(
        base_url=Config.OPENROUTER_BASE_URL,
        api_key=Config.OPENROUTER_API_KEY,
    )
    try:
        completion = client.chat.completions.create(
            model="openai/gpt-4o-mini",
            messages=[{"role": "user", "content": "Hello"}],
        )
        print(f"✅ OpenRouter Connected. Response: {completion.choices[0].message.content}")
        return True
    except Exception as e:
        print(f"❌ OpenRouter Failed: {e}")
        return False

if __name__ == "__main__":
    try:
        Config.validate()
        s_ok = test_shopify()
        o_ok = test_openrouter()
        
        if s_ok and o_ok:
            print("\n✅ All systems operational!")
        else:
            print("\n❌ Some checks failed.")
    except Exception as e:
        print(f"Initialization Error: {e}")
