import json
from collections import Counter
from config import Config
from modules.shopify_client import ShopifyClient

def generate_report():
    print("📊 Generating Collection Report...")
    Config.validate()
    shopify = ShopifyClient()
    
    # 1. Fetch all collections to map GID -> Title
    print("   Fetching collection names...")
    
    # Helper to fetch all
    collections = []
    cursor = None
    has_next = True
    
    while has_next:
        query = """
        query($cursor: String) {
            collections(first: 250, after: $cursor) {
                pageInfo { hasNextPage endCursor }
                edges { node { id title } }
            }
        }
        """
        data = shopify.execute_query(query, {"cursor": cursor})
        for edge in data['data']['collections']['edges']:
            collections.append(edge['node'])
            
        has_next = data['data']['collections']['pageInfo']['hasNextPage']
        cursor = data['data']['collections']['pageInfo']['endCursor']
        
    gid_to_title = {c['id']: c['title'] for c in collections}
    
    # 2. Parse dry_run_output.jsonl
    stats = Counter()
    total_products = 0
    
    try:
        with open("dry_run_output.jsonl", "r", encoding="utf-8") as f:
            for line in f:
                try:
                    data = json.loads(line)
                    total_products += 1
                    target_gids = data.get("target_collections", [])
                    for gid in target_gids:
                        title = gid_to_title.get(gid, f"Unknown Collection ({gid})")
                        stats[title] += 1
                except:
                    continue
    except FileNotFoundError:
        print("❌ dry_run_output.jsonl not found.")
        return

    # 3. Write Report
    report_content = f"# 📊 Collection Distribution Report\n\n"
    report_content += f"**Total Products Processed:** {total_products}\n\n"
    report_content += "| Collection | Count | Bar |\n"
    report_content += "| :--- | :--- | :--- |\n"
    
    for title, count in stats.most_common():
        bar = "█" * int(count / 2)  # Scale down for visual
        report_content += f"| **{title}** | {count} | {bar} |\n"
        
    with open("collection_counts.md", "w", encoding="utf-8") as f:
        f.write(report_content)
        
    print(f"✅ Report generated: collection_counts.md (Processed {total_products} items)")

if __name__ == "__main__":
    generate_report()
