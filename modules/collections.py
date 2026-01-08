from modules.shopify_client import ShopifyClient

def build_collection_map(client: ShopifyClient):
    """
    Fetches all collections and returns a map:
    { "Handle": "GID", "Title": "GID" }
    """
    print("📚 Fetching Collections...")
    
    collection_map = {}
    has_next = True
    cursor = None
    
    while has_next:
        query = """
        query($cursor: String) {
            collections(first: 250, after: $cursor) {
                pageInfo {
                    hasNextPage
                    endCursor
                }
                edges {
                    node {
                        id
                        title
                        handle
                    }
                }
            }
        }
        """
        
        data = client.execute_query(query, {"cursor": cursor})
        collections = data['data']['collections']
        
        for edge in collections['edges']:
            node = edge['node']
            # Map ONLY handle for strict correctness
            if node['handle']:
                collection_map[node['handle']] = node['id']
            
        has_next = collections['pageInfo']['hasNextPage']
        cursor = collections['pageInfo']['endCursor']
        print(f"   Fetched {len(collection_map) // 2} collections so far...")

    print(f"✅ Loaded {len(collection_map) // 2} unique collections.")
    return collection_map
