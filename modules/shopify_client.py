import time
import requests
import json
from config import Config

class ShopifyClient:
    def __init__(self):
        self.shop_url = Config.SHOPIFY_SHOP_URL
        self.access_token = Config.SHOPIFY_ACCESS_TOKEN
        self.api_version = "2024-10"
        self.graphql_url = f"https://{self.shop_url}/admin/api/{self.api_version}/graphql.json"
        self.headers = {
            "X-Shopify-Access-Token": self.access_token,
            "Content-Type": "application/json"
        }

    def execute_query(self, query, variables=None):
        """Executes a standard GraphQL query."""
        payload = {"query": query}
        if variables:
            payload["variables"] = variables
            
        response = requests.post(self.graphql_url, json=payload, headers=self.headers)
        
        # Handle HTTP errors
        if response.status_code != 200:
            raise Exception(f"HTTP Error {response.status_code}: {response.text}")
            
        data = response.json()
        
        # Handle GraphQL errors
        if "errors" in data:
            raise Exception(f"GraphQL Error: {json.dumps(data['errors'], indent=2)}")
            
        return data

    def run_bulk_operation(self, query):
        """Triggers a bulk operation and waits for it to complete."""
        mutation = """
        mutation {
            bulkOperationRunQuery(
                query: """ + json.dumps(query) + """
            ) {
                bulkOperation {
                    id
                    status
                }
                userErrors {
                    field
                    message
                }
            }
        }
        """
        
        print("🚀 Starting Bulk Operation...")
        result = self.execute_query(mutation)
        op_res = result['data']['bulkOperationRunQuery']
        
        if op_res['userErrors']:
            raise Exception(f"Bulk Op Start Failed: {op_res['userErrors']}")
            
        op_id = op_res['bulkOperation']['id']
        print(f"⏳ Bulk Operation ID: {op_id}")
        
        return self._poll_bulk_operation(op_id)

    def _poll_bulk_operation(self, op_id):
        """Polls the bulk operation status until COMPLETED."""
        status_query = """
        query {
            currentBulkOperation {
                id
                status
                errorCode
                url
                objectCount
            }
        }
        """
        
        while True:
            result = self.execute_query(status_query)
            op = result['data']['currentBulkOperation']
            
            if not op or op['id'] != op_id:
                # Sometimes currentBulkOperation is null briefly or switched
                time.sleep(2)
                continue
                
            status = op['status']
            print(f"   Status: {status} (Objects: {op['objectCount']})")
            
            if status == 'COMPLETED':
                if op['url']:
                    return op['url']
                else:
                    return None # Completed but empty
            elif status in ['FAILED', 'CANCELED', 'EXPIRED']:
                raise Exception(f"Bulk Operation Failed: {status} - {op.get('errorCode')}")
                
            time.sleep(5) # Wait 5 seconds before next poll

    def set_metafields(self, product_id, metafields):
        """
        Writes metafields to a product.
        metafields: list of { namespace, key, value, type }
        """
        mutation = """
        mutation metafieldsSet($metafields: [MetafieldsSetInput!]!) {
            metafieldsSet(metafields: $metafields) {
                userErrors {
                    field
                    message
                }
            }
        }
        """
        
        # Add ownerId to each metafield
        formatted_metafields = []
        for m in metafields:
            m_input = m.copy()
            m_input['ownerId'] = product_id
            formatted_metafields.append(m_input)
            
        variables = {
            "metafields": formatted_metafields
        }
        
        result = self.execute_query(mutation, variables)
        user_errors = result['data']['metafieldsSet']['userErrors']
        
        if user_errors:
            print(f"⚠️ Metafield Error for {product_id}: {user_errors}")
            return False
        return True

    def add_products_to_collection(self, collection_id, product_ids):
        """Adds a list of product IDs to a collection."""
        mutation = """
        mutation collectionAddProducts($id: ID!, $productIds: [ID!]!) {
            collectionAddProducts(id: $id, productIds: $productIds) {
                userErrors {
                    field
                    message
                }
            }
        }
        """
        
        variables = {
            "id": collection_id,
            "productIds": product_ids
        }
        
        result = self.execute_query(mutation, variables)
        user_errors = result['data']['collectionAddProducts']['userErrors']
        
        if user_errors:
            print(f"⚠️ Collection Add Error ({collection_id}): {user_errors}")
            return False
        return True

    def remove_products_from_collection(self, collection_id, product_ids):
        """Removes a list of product IDs from a collection."""
        mutation = """
        mutation collectionRemoveProducts($id: ID!, $productIds: [ID!]!) {
            collectionRemoveProducts(id: $id, productIds: $productIds) {
                userErrors {
                    field
                    message
                }
            }
        }
        """
        
        variables = {
            "id": collection_id,
            "productIds": product_ids
        }
        
        result = self.execute_query(mutation, variables)
        user_errors = result['data']['collectionRemoveProducts']['userErrors']
        
        if user_errors:
            print(f"⚠️ Collection Remove Error ({collection_id}): {user_errors}")
            return False
        return True

    def get_product_collections(self, product_id):
        """Fetches the current collections (IDs) for a product."""
        query = """
        query($id: ID!) {
            product(id: $id) {
                collections(first: 50) {
                    edges {
                        node {
                            id
                        }
                    }
                }
            }
        }
        """
        data = self.execute_query(query, {"id": product_id})
        if not data.get('data') or not data['data'].get('product'):
            return []
            
        edges = data['data']['product']['collections']['edges']
        return [edge['node']['id'] for edge in edges]

    def get_product_metafields(self, product_id, namespace):
        """Fetches metafields for a specific namespace."""
        query = """
        query($id: ID!, $namespace: String!) {
            product(id: $id) {
                metafields(first: 20, namespace: $namespace) {
                    edges {
                        node {
                            key
                            value
                        }
                    }
                }
            }
        }
        """
        data = self.execute_query(query, {"id": product_id, "namespace": namespace})
        if not data.get('data') or not data['data'].get('product'):
            return {}
            
        edges = data['data']['product']['metafields']['edges']
        result = {}
        for edge in edges:
            node = edge['node']
            if node:
                result[node['key']] = node['value']
        return result
