from modules.taxonomy import *

def validate_and_fix_classification(data):
    """
    Enforces business rules on the AI output.
    1. Sets defaults (Status=Test).
    2. Validates dependent subcategories.
    3. Cleans up irrelevant fields.
    """
    # Rule 2: Default Status
    if not data.get('status'):
        data['status'] = 'Test'
        
    # Validation: Remove reasoning field if present (it's for CoT only)
    if 'reasoning' in data:
        # We can optionally log it if needed
        # print(f"   Reasoning: {data['reasoning']}")
        del data['reasoning']

    dept = data.get('department')
    
    # Validation: Ensure dependent subcategories are valid for the chosen category
    # The Schema enforcement already handles most of this, but we can do a sanity check if needed.
    # For now, we trust the AI's "closest match" judgment and the Schema strictness.
    pass

    # Clean up irrelevant Apparel Style fields
    if dept == 'Apparel':
        cat = data.get('apparelCategory')
        # Reset all style fields first, then restore the valid one
        # Reset all style fields first, then restore the valid one
        styles = {
            'Tops': 'topsStyle',
            'Pants': 'pantsStyle',
            'Shorts': 'shortsStyle',
            'Outerwear': 'outerwearStyle',
            'Hoodies & Sweaters': 'hoodiesSweatersStyle',
            'Loungewear & Sleepwear': 'loungewearSleepwearStyle',
            'Activewear': 'activewearStyle',
            'Footwear': 'footwearStyle'
        }
        
        valid_style_field = styles.get(cat)
        
        for style_cat, field_name in styles.items():
            if field_name != valid_style_field:
                data[field_name] = None # Clear invalid styles

    return data

def get_metafields_to_write(data):
    """
    Converts the validated data into Shopify Metafield objects.
    Namespace: avery
    """
    metafields = []
    
    # Global Fields
    metafields.append({"namespace": "avery", "key": "department", "value": str(data['department']), "type": "single_line_text_field"})
    metafields.append({"namespace": "avery", "key": "status", "value": str(data['status']), "type": "single_line_text_field"})
    metafields.append({"namespace": "avery", "key": "seasons", "value": str(data['seasons']), "type": "single_line_text_field"})
    
    dept = data['department']
    
    if dept == 'Apparel':
        if data.get('genderTarget'):
            metafields.append({"namespace": "avery", "key": "genderTarget", "value": data['genderTarget'], "type": "single_line_text_field"})
        if data.get('apparelCategory'):
            metafields.append({"namespace": "avery", "key": "apparelCategory", "value": data['apparelCategory'], "type": "single_line_text_field"})
            
        # Add the specific style field if present
        styles = ['topsStyle', 'pantsStyle', 'shortsStyle', 'outerwearStyle', 'hoodiesSweatersStyle', 'loungewearSleepwearStyle', 'activewearStyle', 'footwearStyle']
        for s in styles:
            if data.get(s):
                metafields.append({"namespace": "avery", "key": s, "value": data[s], "type": "single_line_text_field"})

    elif dept == 'Home':
        if data.get('homeCategory'):
            metafields.append({"namespace": "avery", "key": "homeCategory", "value": data['homeCategory'], "type": "single_line_text_field"})
        if data.get('homeSubcategory'):
            metafields.append({"namespace": "avery", "key": "homeSubcategory", "value": data['homeSubcategory'], "type": "single_line_text_field"})

    elif dept == 'Gadgets':
        if data.get('gadgetsCategory'):
            metafields.append({"namespace": "avery", "key": "gadgetsCategory", "value": data['gadgetsCategory'], "type": "single_line_text_field"})
        if data.get('gadgetsSubcategory'):
            metafields.append({"namespace": "avery", "key": "gadgetsSubcategory", "value": data['gadgetsSubcategory'], "type": "single_line_text_field"})

    elif dept == 'Outdoors':
        if data.get('outdoorsCategory'):
            metafields.append({"namespace": "avery", "key": "outdoorsCategory", "value": data['outdoorsCategory'], "type": "single_line_text_field"})
        if data.get('outdoorsSubcategory'):
            metafields.append({"namespace": "avery", "key": "outdoorsSubcategory", "value": data['outdoorsSubcategory'], "type": "single_line_text_field"})

    elif dept == 'Accessories':
        if data.get('accessoriesCategory'):
            metafields.append({"namespace": "avery", "key": "accessoriesCategory", "value": data['accessoriesCategory'], "type": "single_line_text_field"})
        if data.get('accessoriesSubcategory'):
            metafields.append({"namespace": "avery", "key": "accessoriesSubcategory", "value": data['accessoriesSubcategory'], "type": "single_line_text_field"})

    return metafields

    return metafields

# Strict Google Category Mapping (Internal -> Google String)
# We now map based on (Category, Subcategory/Style) if possible.
GOOGLE_CATEGORY_MAP = {
    # Apparel
    ("Tops", "T-Shirt"): "Apparel & Accessories > Clothing > Shirts & Tops > T-Shirts",
    ("Tops", "Tank Top"): "Apparel & Accessories > Clothing > Shirts & Tops > Tank Tops",
    ("Tops", "Polo"): "Apparel & Accessories > Clothing > Shirts & Tops > Polo Shirts",
    ("Tops", "Button-Up"): "Apparel & Accessories > Clothing > Shirts & Tops > Dress Shirts",
    ("Tops", None): "Apparel & Accessories > Clothing > Shirts & Tops",

    ("Pants", "Jeans"): "Apparel & Accessories > Clothing > Pants > Jeans",
    ("Pants", "Leggings"): "Apparel & Accessories > Clothing > Pants > Leggings",
    ("Pants", "Trousers"): "Apparel & Accessories > Clothing > Pants",
    ("Pants", "Dress Pants"): "Apparel & Accessories > Clothing > Pants",
    ("Pants", "Joggers"): "Apparel & Accessories > Clothing > Pants",
    ("Pants", None): "Apparel & Accessories > Clothing > Pants",
    
    ("Shorts", None): "Apparel & Accessories > Clothing > Shorts",
    
    ("Outerwear", "Jacket"): "Apparel & Accessories > Clothing > Outerwear > Coats & Jackets",
    ("Outerwear", "Coat"): "Apparel & Accessories > Clothing > Outerwear > Coats & Jackets",
    ("Outerwear", "Vest"): "Apparel & Accessories > Clothing > Outerwear > Vests",
    ("Outerwear", None): "Apparel & Accessories > Clothing > Outerwear",

    ("Hoodies & Sweaters", "Hoodie"): "Apparel & Accessories > Clothing > Activewear > Hoodies & Sweatshirts", 
    ("Hoodies & Sweaters", None): "Apparel & Accessories > Clothing > Activewear",

    ("Activewear", None): "Apparel & Accessories > Clothing > Activewear",
    ("Loungewear & Sleepwear", "Pajama Set"): "Apparel & Accessories > Clothing > Sleepwear & Loungewear > Pajamas",
    ("Loungewear & Sleepwear", None): "Apparel & Accessories > Clothing > Sleepwear & Loungewear",
    
    ("Footwear", "Sneakers"): "Apparel & Accessories > Shoes",
    ("Footwear", "Boots"): "Apparel & Accessories > Shoes > Boots",
    ("Footwear", "Sandals & Slides"): "Apparel & Accessories > Shoes > Sandals",
    ("Footwear", None): "Apparel & Accessories > Shoes",

    # Accessories
    ("Hats & Headwear", None): "Apparel & Accessories > Clothing Accessories > Hats",
    ("Scarves", None): "Apparel & Accessories > Clothing Accessories > Scarves & Shawls",
    ("Gloves", None): "Apparel & Accessories > Clothing Accessories > Gloves & Mittens",
    ("Bags", None): "Luggage & Bags",
    ("Belts", None): "Apparel & Accessories > Clothing Accessories > Belts",
    ("Jewelry", None): "Apparel & Accessories > Jewelry",
    
    # Home
    ("Decor", None): "Home & Garden > Decor",
    ("Lighting", None): "Home & Garden > Lighting",
    ("Bedding & Textiles", None): "Home & Garden > Linens & Bedding",
    ("Kitchen & Dining", None): "Home & Garden > Kitchen & Dining",
    ("Bath", None): "Home & Garden > Bathroom Accessories",
}

def get_google_shopping_metafields(data, existing_metafields=None):
    """
    Generates the mm-google-shopping and google/custom metafields.
    Respects existing fields if provided in matching map format.
    """
    metafields = []
    
    # Existing Check Helper
    existing_map = existing_metafields or {}
    
    # helper
    def add(namespace, key, value, overwrite=True):
        full_key = f"{namespace}.{key}"
        # SKIP if NOT overwrite and field exists
        if not overwrite and full_key in existing_map:
            return 
        if value:
            # Sanitization: Ensure string and remove brackets if any
            clean_val = str(value).replace("[", "").replace("]", "").replace("'", "").replace('"', "")
            metafields.append({"namespace": namespace, "key": key, "value": clean_val, "type": "single_line_text_field"})

    # mm-google-shopping (Custom Labels - Reverting to Standard Mapping)
    # 0: Department (e.g. Apparel)
    add("mm-google-shopping", "custom_label_0", data.get('department'), overwrite=True)
    
    # 1: Gender (Replaces Status)
    add("mm-google-shopping", "custom_label_1", data.get('genderTarget'), overwrite=True)
    
    # 2 & 3: Category & Style/Subcategory (Dynamic)
    dept = data.get('department')
    cat = None
    sub = None
    
    if dept == 'Apparel':
        cat = data.get('apparelCategory') # Label 2
        styles = ['topsStyle', 'pantsStyle', 'shortsStyle', 'outerwearStyle', 'hoodiesSweatersStyle', 'loungewearSleepwearStyle', 'activewearStyle', 'footwearStyle']
        for s in styles:
            if data.get(s):
                sub = data[s] # Label 3
                break
                
    elif dept == 'Accessories':
        cat = data.get('accessoriesCategory')
        sub = data.get('accessoriesSubcategory')
        
    elif dept == 'Home':
        cat = data.get('homeCategory')
        sub = data.get('homeSubcategory')
        
    elif dept == 'Gadgets':
        cat = data.get('gadgetsCategory')
        sub = data.get('gadgetsSubcategory')
        
    elif dept == 'Outdoors':
        cat = data.get('outdoorsCategory')
        sub = data.get('outdoorsSubcategory')

    add("mm-google-shopping", "custom_label_2", cat, overwrite=True)
    add("mm-google-shopping", "custom_label_3", sub, overwrite=True)
    
    # Dynamic New Category (Override Label 2 if "Other")
    if cat == 'Other' and data.get('newCategorySuggestion'):
         add("mm-google-shopping", "custom_label_2", data.get('newCategorySuggestion'), overwrite=True)
    
    # 4: Season (Replaces Intent)
    add("mm-google-shopping", "custom_label_4", data.get('seasons'), overwrite=True)
    
    # --- STANDARD GOOGLE FIELDS (Safe Write: Do Not Overwrite) ---
    
    # google.age_group
    age_group = data.get('googleAgeGroup') or "adult"
    add("google", "age_group", age_group, overwrite=False)
    
    # google.gender (Map Men->male, Women->female)
    gender_raw = data.get('genderTarget')
    gender_map = {"Men": "male", "Women": "female"}
    if gender_raw:
        gender_val = gender_map.get(gender_raw, "unisex")
        add("google", "gender", gender_val, overwrite=False)
    else:
        add("google", "gender", "unisex", overwrite=False)
        
    # google.pattern
    add("google", "pattern", data.get('googlePattern'), overwrite=False)
    
    # google.product_highlight
    add("google", "product_highlight", data.get('productHighlight'), overwrite=False)
    
    # google.google_product_category (Granular Mapping)
    
    # 1. GPC: Try specific (Cat, Sub) match first
    gpc_string = GOOGLE_CATEGORY_MAP.get((cat, sub))
    
    # 2. GPC: Try generic (Cat, None) match
    if not gpc_string:
        gpc_string = GOOGLE_CATEGORY_MAP.get((cat, None))
        
    # 3. Fallback to broad department map
    if not gpc_string:
        if dept == "Apparel": gpc_string = "Apparel & Accessories > Clothing"
        elif dept == "Home": gpc_string = "Home & Garden"
        elif dept == "Accessories": gpc_string = "Apparel & Accessories > Clothing Accessories"
        else: gpc_string = f"{dept} > {cat}" # Last resort
        
    add("google", "google_product_category", gpc_string, overwrite=False)
    
    # 2. Product Type: Internal Path (Department > Category > Subcategory)
    # User Request: "simply be 'Trousers'"
    
    # Logic: Use Subcategory (Style) if available, else Category.
    simple_product_type = sub if sub else cat
    
    add("custom", "product_type", simple_product_type, overwrite=False)
    
    return metafields

# Hardcoded Collection Handles (Exact Mapping)
TOP_LEVEL_HANDLES = {
    "Apparel": "apparel",       # Note: lowercase per user spec
    "Accessories": "Accessories",
    "Home": "Home",
    "Gadgets": "Gadgets",
    "Outdoors": "Outdoors",
    "Men": "Men",
    "Women": "Women",
    "Unisex": "Unisex"
}

APPAREL_SUBCOLLECTIONS = {
    ("Men", "Tops"): "men-tops",
    ("Men", "Pants"): "men-pants",
    ("Men", "Shorts"): "men-shorts",
    ("Men", "Outerwear"): "men-outwear",
    ("Men", "Hoodies & Sweaters"): "men-hoodies-sweaters",
    ("Men", "Loungewear & Sleepwear"): "men-loungewear-Sleepwear",
    ("Men", "Activewear"): "men-activewear",
    ("Women", "Tops"): "women-tops",
    ("Women", "Pants"): "women-pants",
    ("Women", "Shorts"): "women-shorts",
    ("Women", "Outerwear"): "women-outerwear",
    ("Women", "Hoodies & Sweaters"): "women-hoodies-sweaters",
    ("Women", "Loungewear & Sleepwear"): "women-loungewear-Sleepwear",
    ("Women", "Activewear"): "women-activewear"
}

HOME_SUBCOLLECTIONS_HANDLES = {
    "Decor": "home-decor",
    "Lighting": "home-Lighting",
    "Bedding & Textiles": "home-Textiles",
    "Kitchen & Dining": "home-Dining",
    "Organization & Storage": "home-oraganization-storage",
    "Bath": "home-bath",
    "Cleaning": "home-cleaning"
}

GADGETS_SUBCOLLECTIONS_HANDLES = {
    "Phone Accessories": "gadgets-phone-accesories",
    "Audio": "gadgets-audio",
    "Smart Home": "gadgets-smart-home",
    "Computer Accessories": "gadgets-computer-accessories",
    "Cables & Adapters": "gadgets=cables-adapters",
    "Travel Gadgets": "gadgets-travel-gadgets"
}

OUTDOORS_SUBCOLLECTIONS_HANDLES = {
    "Camping & Hiking": "outdoors-camping-hiking",
    "Backyard & Patio": "outdoors-backyard-patio",
    "Sports & Games": "outdoors-sports-games",
    "Outdoor Cooking": "outdoors-outdoor-cooking",
    "Outdoor Lighting & Gear": "outdoors-outdoor-lighting-gear",
    "Travel Gear": "outdoors-travel-gear"
}

ACCESSORIES_SUBCOLLECTIONS_HANDLES = {
    "Hats & Headwear": "accessories-hats-headwear",
    "Scarves": "accessories-scarves",
    "Gloves": "accessories-gloves",
    "Bags": "accessories-bags",
    "Belts": "accessories-belts",
    "Wallets & Cardholders": "accessories-wallet-cardholders",
    "Sunglasses & Eyewear": "accessories-sunglasses-eyewear",
    "Jewelry": "accessories-jewelery",
    "Hair Accessories": "accessories-hair-accessories",
    "Watches": "accessories-watches"
}

def get_target_collections(data, collection_map):
    """
    Determines the list of Collection GIDs to add the product to.
    """
    target_handles = []
    dept = data['department']
    
    # 1. Top-Level Department
    if dept in TOP_LEVEL_HANDLES:
        target_handles.append(TOP_LEVEL_HANDLES[dept])
    
    # 2. Subcollections
    if dept == 'Apparel':
        gender = data.get('genderTarget')
        
        # Determine genders to target
        target_genders = []
        if gender in ['Men', 'Women']:
            target_genders = [gender]
            
        cat = data.get('apparelCategory')
        
        for g in target_genders:
             # Gender Top-Level (e.g., "Men", "Women")
             if g in TOP_LEVEL_HANDLES:
                 target_handles.append(TOP_LEVEL_HANDLES[g])
                 
             # Subcollections
             if cat and cat != 'Other':
                 key = (g, cat)
                 if key in APPAREL_SUBCOLLECTIONS:
                     target_handles.append(APPAREL_SUBCOLLECTIONS[key])

    elif dept == 'Home':
        cat = data.get('homeCategory')
        if cat and cat != 'Other':
            if cat in HOME_SUBCOLLECTIONS_HANDLES:
                target_handles.append(HOME_SUBCOLLECTIONS_HANDLES[cat])

    elif dept == 'Gadgets':
        cat = data.get('gadgetsCategory')
        if cat and cat != 'Other':
            if cat in GADGETS_SUBCOLLECTIONS_HANDLES:
                target_handles.append(GADGETS_SUBCOLLECTIONS_HANDLES[cat])

    elif dept == 'Outdoors':
        cat = data.get('outdoorsCategory')
        if cat and cat != 'Other':
            if cat in OUTDOORS_SUBCOLLECTIONS_HANDLES:
                target_handles.append(OUTDOORS_SUBCOLLECTIONS_HANDLES[cat])

    elif dept == 'Accessories':
        cat = data.get('accessoriesCategory')
        if cat and cat != 'Other':
            if cat in ACCESSORIES_SUBCOLLECTIONS_HANDLES:
                target_handles.append(ACCESSORIES_SUBCOLLECTIONS_HANDLES[cat])

    # Resolve to GIDs
    gids = []
    for h in target_handles:
        # Try exact handle match first, then case-insensitive
        gid = collection_map.get(h) or collection_map.get(h.lower())
        
        # Fallback: Try to find by Title if handle fails (some maps might use title)
        # But we strongly rely on handles here.
        
        if gid:
            gids.append(gid)
            
    return list(set(gids)) # Unique GIDs

def get_all_managed_handles():
    """
    Returns a set of all collection handles that this script manages.
    Used to determine which collections can be safely removed from a product.
    """
    handles = set(TOP_LEVEL_HANDLES.values())
    handles.update(APPAREL_SUBCOLLECTIONS.values())
    handles.update(HOME_SUBCOLLECTIONS_HANDLES.values())
    handles.update(GADGETS_SUBCOLLECTIONS_HANDLES.values())
    handles.update(OUTDOORS_SUBCOLLECTIONS_HANDLES.values())
    handles.update(ACCESSORIES_SUBCOLLECTIONS_HANDLES.values())
    return handles
