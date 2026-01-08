import json
import time
from config import Config
from modules.shopify_client import ShopifyClient
from modules.openai_client import AIClassifier
from modules.collections import build_collection_map
from modules.taxonomy import PRODUCT_SCHEMA
from modules.taxonomy import PRODUCT_SCHEMA
from modules.processor import validate_and_fix_classification, get_metafields_to_write, get_target_collections, get_all_managed_handles, get_google_shopping_metafields

def main():
    print("🚀 Starting Shopify Product Classifier...")
    
    # Stats
    from collections import Counter
    category_stats = Counter()
    new_categories = set()
    total_processed = 0
    
    # 1. Init
    Config.validate()
    shopify = ShopifyClient()
    ai = AIClassifier()
    
    # 2. Build Collection Map
    collection_map = build_collection_map(shopify)
    
    # Pre-calculate Managed GIDs for efficient lookup
    managed_handles = get_all_managed_handles()
    managed_gids = set()
    for h in managed_handles:
        gid = collection_map.get(h) or collection_map.get(h.lower())
        if gid:
            managed_gids.add(gid)
    print(f"✅ Indexed {len(managed_gids)} managed collections for potential cleanup.")
    
    # 3. Bulk Operation
    print("\n📦 Starting Bulk Export...")
    query = """
    {
      products {
        edges {
          node {
            id
            title
            description
            productType
            vendor
            options {
              name
              values
            }
          }
        }
      }
    }
    """
    # Note: For real bulk ops, we need the JSONL format. 
    # The query above is for standard pagination. 
    # For Bulk Ops, the query structure is slightly different (no edges/node).
    
    bulk_query = """
    {
      products {
        edges {
          node {
            id
            title
            descriptionHtml
            productType
            vendor
            options {
              name
              values
            }
            images(first: 1) {
              edges {
                node {
                  url
                }
              }
            }
            metafields(first: 10, namespace: "mm-google-shopping") {
              edges {
                node {
                  key
                  value
                }
              }
            }
            google_mf: metafields(first: 10, namespace: "google") {
              edges {
                node {
                  key
                  value
                }
              }
            }
            custom_mf: metafields(first: 10, namespace: "custom") {
              edges {
                node {
                  key
                  value
                }
              }
            }
          }
        }
      }
    }
    """
    
    jsonl_url = shopify.run_bulk_operation(bulk_query)
    
    if not jsonl_url:
        print("⚠️ No data returned from Bulk Operation.")
        return

    print(f"⬇️ Downloading JSONL from {jsonl_url}...")
    import requests
    response = requests.get(jsonl_url, stream=True)
    
    # 4. Process Line by Line
    print("\n🧠 Processing Products...")
    
    # RESUME LOGIC: Load existing
    processed_ids = set()
    import os
    if os.path.exists("dry_run_output.jsonl"):
        print("   📂 Found existing log. Reading processed IDs to resume...")
        with open("dry_run_output.jsonl", "r", encoding="utf-8") as f:
            for line in f:
                try:
                    p = json.loads(line)
                    processed_ids.add(p['productId'])
                except: pass
        print(f"   ⏩ Resuming! Skipping {len(processed_ids)} already processed items.")
    
    # Open in APPEND mode
    dry_run_file = open("dry_run_output.jsonl", "a", encoding="utf-8")
    
    count = 0
    for line in response.iter_lines():
        if not line: continue
        
        try:
            product = json.loads(line)
        except json.JSONDecodeError:
            continue
            
        # Resume Check (Safe)
        pid = product.get('id')
        if pid and pid in processed_ids:
            continue
            
        # Skip child nodes (must satisfy schema)
        if 'title' not in product: 
            # This is likely a child node
            continue
            
        count += 1
        total_processed += 1
        print(f"[{count}] Classifying: {product['title']}")
        
        # Get Image URL if available
        image_url = None
        if product.get('images') and product['images']['edges']:
            image_url = product['images']['edges'][0]['node']['url']
        
        # A. Classify
        print("   ...Waiting for AI...")
        start_ai = time.time()
        classification = ai.classify_product(product, PRODUCT_SCHEMA, image_url)
        print(f"   ...AI took {time.time() - start_ai:.2f}s")
        
        if not classification:
            print("   ❌ Classification Failed")
            continue
            
        # C. Prepare Writes
        # 1. Fetch existing fields to prevent overwrite
        existing_map = {}
        
        # Helper to parse graph edges
        def parse_meta(key_name, namespace_prefix):
            if product.get(key_name) and product[key_name]['edges']:
                for edge in product[key_name]['edges']:
                    node = edge['node']
                    existing_map[f"{namespace_prefix}.{node['key']}"] = node['value']
                    
        parse_meta('metafields', 'mm-google-shopping')
        parse_meta('google_mf', 'google')
        parse_meta('custom_mf', 'custom')
        
        metafields = get_metafields_to_write(classification)
        
        # Add Google Fields with Existence Check
        google_meta = get_google_shopping_metafields(classification, existing_metafields=existing_map)
        metafields.extend(google_meta)

        # Google Shopping Logic (Legacy Check for custom labels only)
        # We check simple count now
        if google_meta:
             print(f"   ➕ Prepared {len(google_meta)} Google Shopping/Custom fields")

        target_collection_gids = get_target_collections(classification, collection_map)
        
        # D. Collection Logic (Add/Remove)
        # Fetch current collections to determine delta
        current_collection_ids = shopify.get_product_collections(product['id'])
        current_gids_set = set(current_collection_ids)
        target_gids_set = set(target_collection_gids)
        
        # Collections to Add: In Target but not currently present
        to_add = list(target_gids_set - current_gids_set)
        
        # Collections to Remove: Currently present AND is a managed collection AND NOT in target
        to_remove = [gid for gid in current_collection_ids if gid in managed_gids and gid not in target_gids_set]
        
        # E. Log (Dry Run)
        log_entry = {
            "productId": product['id'],
            "title": product['title'],
            "classification": classification,
            "metafields": metafields,
            "target_collections": target_collection_gids,
            "current_collections": current_collection_ids,
            "to_add": to_add,
            "to_remove": to_remove
        }
        dry_run_file.write(json.dumps(log_entry) + "\n")
        
        # F. Write to Shopify
        msg = f"   Writing to Shopify for {product['id']}..."
        print(msg)
        with open("execution_log.txt", "a", encoding="utf-8") as f:
            f.write(msg + "\n")
            
        start_meta = time.time()
        shopify.set_metafields(product['id'], metafields)
        print(f"   ...Metafields write took {time.time() - start_meta:.2f}s")
        
        # Add Logic
        if to_add:
             for cid in to_add:
                start_coll = time.time()
                success = shopify.add_products_to_collection(cid, [product['id']])
                print(f"   ...Collection ADD {cid} took {time.time() - start_coll:.2f}s")
                if not success:
                    with open("execution_log.txt", "a", encoding="utf-8") as f:
                        f.write(f"   ⚠️ Failed to add to collection {cid}\n")
                        
        # Remove Logic
        if to_remove:
            for cid in to_remove:
                start_coll = time.time()
                success = shopify.remove_products_from_collection(cid, [product['id']])
                print(f"   ...Collection REMOVE {cid} took {time.time() - start_coll:.2f}s")
                if not success:
                    with open("execution_log.txt", "a", encoding="utf-8") as f:
                         f.write(f"   ⚠️ Failed to remove from collection {cid}\n")

    # --- REPORTING ---
    print("\n" + "="*50)
    print("📊 CLASSIFICATION REPORT")
    print("="*50)
    print(f"Total Products Processed: {total_processed}")
    
    if new_categories:
        print("\n✨ NEW CATEGORIES CREATED:")
        for nc in sorted(new_categories):
            print(f"  - {nc}")
    else:
        print("\n✨ No new dynamic categories were created.")
        
    print("\n📦 CATEGORY DISTRIBUTION:")
    for cat, count in category_stats.most_common():
        print(f"  - {cat}: {count}")
    print("="*50 + "\n")

    dry_run_file.close()
    print(f"\n✅ Done! Processed {count} products. Check dry_run_output.jsonl")

if __name__ == "__main__":
    main()
