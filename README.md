# Shopify Product Classifier & AI Tagger

A robust, AI-powered Python automation tool designed to classify Shopify products into a strict taxonomy and strictly manage their collection assignments.

## 🎯 **Core Objectives**

1.  **Strict Classification**: Uses GPT-4o (Vision) to categorize products into a predefined taxonomy (Dept > Category > Subcategory).
2.  **Collection Safety**:
    *   **Allow-List Policy**: The script *only* manages a specific set of collections (e.g., `men-tops`, `home-decor`).
    *   **Zero-Side-Effect**: Populating these collections will **NEVER** remove products from other collections (e.g., "New Arrivals", "Sale").
3.  **SEO & Google Shopping**:
    *   **Google Product Category**: Granular mapping (e.g., `Outerwear` + `Jacket` -> `Apparel & Accessories > Clothing > Outerwear > Coats & Jackets`).
    *   **Custom Labels**:
        *   `custom_label_0`: Department
        *   `custom_label_1`: Gender (Men/Women/Unisex)
        *   `custom_label_2`: Category
        *   `custom_label_3`: Subcategory
        *   `custom_label_4`: Season (Strict: Defaults to "All" unless exclusively Winter/Summer).
    *   **Product Type**: Simplified to just the Subcategory/Style (e.g., "Trousers").
    *   **Standard Fields**: `google.age_group`, `google.gender` (Strict Mapping), `google.pattern`.
4.  **Safe-Write Mode**:
    *   Reads existing metafields first.
    *   **NEVER** overwrites existing valid data in `google` or `custom` namespaces.
    *   Only fills in missing data gaps.

---

## 🏗️ **Architecture**

### **1. `main.py` (The Orchestrator)**
*   **Bulk API**: Uses Shopify's GraphQL Bulk Operation API to stream products efficiently.
*   **AI Pipeline**: Sends Product Title + Description + **Image** to OpenAI.
*   **Logic**:
    *   Classifies product.
    *   Calculates target collections logic (Handle based).
    *   Diffs existing vs. target collections (strictly within the managed list).
    *   Writes updates to Shopify. (Start from scratch enabled).

### **2. `modules/taxonomy.py` (The Brain)**
*   Defines the **Strict Enums** for:
    *   `Departments` (Apparel, Home, Gadgets...)
    *   `Categories` (Tops, Pants, Decor...)
    *   `Genders` (Men, Women)
*   **JSON Schema**: Enforces the AI to output strictly structured data.

### **3. `modules/processor.py` (The Translator)**
*   **Validation**: Cleans AI output.
*   **Mapping**:
    *   **Google Category**: Granular mapping based on (Category, Subcategory).
    *   **Product Type**: Sets `custom.product_type` to Subcategory.
    *   **Gender**: Maps Internal "Men" -> Google "male".
*   **Metafield Gen**: Generates the payload.

### **4. `modules/collections.py` (The Map)**
*   Fetches *all* Shopify collections on startup.
*   Builds a generic `Handle -> GID` map for fast lookups (e.g., matches `men-pants` handle to its ID).

---

## 🛠️ **Setup & Configuration**

### **Prerequisites**
*   Python 3.10+
*   Shopify Admin API Access Token (Custom App)
*   OpenAI / OpenRouter API Key

### **Environment Variables (.env)**
```bash
SHOPIFY_SHOP_URL="your-shop.myshopify.com"
SHOPIFY_ACCESS_TOKEN="shpat_xxxxxxxxxxxx"
OPENROUTER_API_KEY="sk-or-xxxxxxxxxxxx"
OPENAI_MODEL_NAME="openai/gpt-4o" # Vision capable model required
```

---

## 🚀 **Usage**

### **Standard Run**
```bash
python main.py
```
*   This will start the bulk export, download the stream, and process products one by one.
*   **Live Mode**: Writes changes directly to Shopify.
*   **Logs**: Outputs progress to `execution_log.txt` (if configured) and `dry_run_output.jsonl`.
*   **Resume**: If `dry_run_output.jsonl` exists, the script will skip already processed IDs. To start fresh, delete this file (already done for this run).

---

## 🛡️ **Safety Protocols**

1.  **Collection Safeguard**:
    *   The script calculates `to_remove` lists ONLY from `managed_gids` (defined in `processor.py`).
    *   If a product is in a manual collection "Summer Sale", the script ignores it.

2.  **Metafield Safeguard**:
    *   Before writing `google.gender`, it checks if `google.gender` exists.
    *   If yes -> SKIP.
    *   If no -> WRITE.

---

## 📊 **Reporting**

*   **Console**: Real-time status of each item.
*   **`dry_run_output.jsonl`**: A JSON Line file containing the full classification, reasoning, and update payload for every processed product.
