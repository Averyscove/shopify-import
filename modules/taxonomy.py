# Taxonomy and Schema Definition

# Allowed Values Constants
DEPARTMENTS = ["Apparel", "Accessories", "Home", "Gadgets", "Outdoors"]
STATUSES = ["Test", "Scale", "Exclude"]
SEASONS = ["Winter", "Summer", "Spring", "Fall", "All"]

# Apparel
GENDERS = ["Men", "Women"] 
APPAREL_CATEGORIES = ["Tops", "Pants", "Shorts", "Outerwear", "Hoodies & Sweaters", "Loungewear & Sleepwear", "Activewear", "Footwear", "Other"]
TOPS_STYLES = ["T-Shirt", "Long Sleeve", "Button-Up", "Polo", "Tank Top", "Blouse", "Turtleneck", "Other"]
PANTS_STYLES = ["Trousers", "Dress Pants", "Chinos", "Jeans", "Joggers", "Sweatpants", "Cargo", "Leggings", "Other"]
SHORTS_STYLES = ["Casual", "Athletic", "Cargo", "Denim", "Swim", "Chino", "Dress", "Other"]
OUTERWEAR_STYLES = ["Jacket", "Coat", "Puffer", "Parka", "Windbreaker", "Vest", "Rain Jacket", "Other"]
HOODIES_STYLES = ["Hoodie", "Zip Hoodie", "Crewneck Sweatshirt", "Sweater", "Cardigan", "Turtleneck Sweater", "Other"]
LOUNGE_STYLES = ["Pajama Set", "Pajama Top", "Pajama Bottom", "Robe", "Lounge Set", "Lounge Pants", "Other"]
ACTIVE_STYLES = ["Training Top", "Training Bottom", "Compression", "Running", "Gym Set", "Other"]
FOOTWEAR_STYLES = ["Sneakers", "Boots", "Sandals & Slides", "Dress Shoes", "Loafers", "Slippers", "Heels", "Flats", "Other"]

# Home
HOME_CATEGORIES = ["Decor", "Lighting", "Bedding & Textiles", "Kitchen & Dining", "Organization & Storage", "Bath", "Cleaning", "Other"]
HOME_SUBCATEGORIES = {
    "Decor": ["Wall Art & Prints", "Canvas Art", "Wall Decals & Signs", "Mirrors", "Decorative Objects", "Vases & Planters", "Candles & Diffusers", "Seasonal Decor", "Tabletop Centerpieces", "Rugs & Mats", "Other"],
    "Lighting": ["Lamps", "Night Lights", "LED Strips", "String Lights", "Decorative LED Signs", "Smart Lighting", "Outdoor Lighting", "Other"],
    "Bedding & Textiles": ["Blankets & Throws", "Pillows & Cushions", "Bedding Sets", "Comforters & Duvets", "Mattress Pads & Toppers", "Curtains & Drapes", "Other"],
    "Kitchen & Dining": ["Food Prep Tools", "Cooking Tools", "Drinkware", "Serveware", "Storage Containers", "Kitchen Organization", "Bakeware", "Other"],
    "Organization & Storage": ["Closet & Wardrobe", "Kitchen Storage", "Bathroom Storage", "Laundry Storage", "Drawer Organizers", "Shelves, Racks & Hooks", "Bins, Boxes & Baskets", "Other"],
    "Bath": ["Shower Accessories", "Soap Dispensers & Holders", "Toilet Accessories", "Bathroom Decor", "Towels", "Other"],
    "Cleaning": ["Dusting Tools", "Lint & Hair Removal", "Floor Cleaning", "Scrubbers & Sponges", "Dish Cleaning", "Storage for Cleaning", "Other"],
    "Other": ["Other"]
}

# Gadgets
GADGETS_CATEGORIES = ["Phone Accessories", "Audio", "Smart Home", "Computer Accessories", "Cables & Adapters", "Travel Gadgets", "Other"]
GADGETS_SUBCATEGORIES = {
    "Phone Accessories": ["Phone Cases", "Screen Protectors", "Chargers", "Cables", "Power Banks", "Mounts & Holders", "Stands & Grips", "Camera Accessories", "Other"],
    "Audio": ["Earbuds", "Headphones", "Speakers", "Audio Adapters", "Other"],
    "Smart Home": ["Smart Plugs", "Smart Lighting Controls", "Sensors", "Security Accessories", "Other"],
    "Computer Accessories": ["Keyboards", "Mice", "Stands & Holders", "Hubs & Docks", "Webcams", "Cables & Adapters", "Other"],
    "Cables & Adapters": ["Charging Cables", "Data Cables", "Adapters", "Extension Cables", "Other"],
    "Travel Gadgets": ["Travel Adapter", "Travel Charger", "Cable Organizer", "Tracking Tag", "Other"],
    "Other": ["Other"]
}

# Outdoors
OUTDOORS_CATEGORIES = ["Camping & Hiking", "Backyard & Patio", "Sports & Games", "Outdoor Cooking", "Outdoor Lighting & Gear", "Travel Gear", "Other"]
OUTDOORS_SUBCATEGORIES = {
    "Camping & Hiking": ["Tents & Shelters", "Sleeping Gear", "Camp Kitchen", "Hydration", "Navigation Tools", "Survival & Safety", "Backpacks & Daypacks", "Tools & Accessories", "Other"],
    "Backyard & Patio": ["Outdoor Seating", "Shade Gear", "Garden Tools", "Outdoor Decor", "Fire Pit Accessories", "Other"],
    "Sports & Games": ["Yard Games", "Ball Sports", "Fitness Equipment", "Water Sports Gear", "Winter Sports Gear", "Other"],
    "Outdoor Cooking": ["BBQ Tools", "Grilling Accessories", "Portable Stoves", "Coolers", "Other"],
    "Outdoor Lighting & Gear": ["Lanterns", "Headlamps", "Flashlights", "Solar Lights", "Other"],
    "Travel Gear": ["Packing Cubes", "Luggage Accessories", "Car Organizers", "Travel Pillows", "Dry Bags", "Other"],
    "Other": ["Other"]
}

# Accessories
ACCESSORIES_CATEGORIES = ["Hats & Headwear", "Scarves", "Gloves", "Bags", "Belts", "Wallets & Cardholders", "Sunglasses & Eyewear", "Jewelry", "Hair Accessories", "Watches", "Other"]
ACCESSORIES_SUBCATEGORIES = {
    "Hats & Headwear": ["Beanie / Toque", "Baseball Cap", "Bucket Hat", "Fedora / Brim Hat", "Trapper / Earflap", "Sun Hat", "Visor", "Balaclava", "Other"],
    "Scarves": ["Winter Scarf", "Lightweight Scarf", "Infinity Scarf", "Shawl / Wrap", "Neck Gaiter", "Other"],
    "Gloves": ["Winter Gloves", "Mittens", "Touchscreen Gloves", "Work Gloves", "Sports Gloves", "Other"],
    "Bags": ["Backpack", "Tote Bag", "Crossbody", "Handbag", "Duffel", "Waist Bag", "Travel Bag", "Other"],
    "Belts": ["Dress Belt", "Casual Belt", "Braided Belt", "Stretch Belt", "Utility Belt", "Other"],
    "Wallets & Cardholders": ["Wallet", "Cardholder", "Coin Purse", "Passport Wallet", "Phone Wallet", "RFID Wallet", "Other"],
    "Sunglasses & Eyewear": ["Sunglasses", "Blue Light Glasses", "Reading Glasses", "Sports Sunglasses", "Eyewear Accessories", "Other"],
    "Jewelry": ["Necklace", "Bracelet", "Ring", "Earrings", "Anklet", "Other"],
    "Hair Accessories": ["Hair Clips", "Headbands", "Hair Ties", "Scrunchies", "Hairpins", "Other"],
    "Watches": ["Analog Watch", "Digital Watch", "Smartwatch", "Watch Band", "Other"],
    "Other": ["Other"]
}

# JSON Schema for OpenAI Structured Outputs
PRODUCT_SCHEMA = {
    "type": "object",
    "properties": {
        "reasoning": {"type": "string", "description": "Step-by-step logic explaining the classification choice."},
        "department": {"type": "string", "enum": DEPARTMENTS},
        "status": {"type": "string", "enum": STATUSES},
        "intentPrimary": {"type": "string", "description": "Primary intent or aesthetic style (e.g. 'Aesthetic Style', 'Gift', 'Essential')."},
        "seasons": {"type": "string", "enum": SEASONS},
        
        # New Category Suggestion
        "newCategorySuggestion": {"type": ["string", "null"], "description": "If Category is 'Other', suggest a new Category name here."},
        
        # Apparel Fields
        "genderTarget": {"type": ["string", "null"], "enum": GENDERS + [None]},
        "apparelCategory": {"type": ["string", "null"], "enum": APPAREL_CATEGORIES + [None]},
        "topsStyle": {"type": ["string", "null"], "enum": TOPS_STYLES + [None]},
        "pantsStyle": {"type": ["string", "null"], "enum": PANTS_STYLES + [None]},
        "shortsStyle": {"type": ["string", "null"], "enum": SHORTS_STYLES + [None]},
        "outerwearStyle": {"type": ["string", "null"], "enum": OUTERWEAR_STYLES + [None]},
        "hoodiesSweatersStyle": {"type": ["string", "null"], "enum": HOODIES_STYLES + [None]},
        "loungewearSleepwearStyle": {"type": ["string", "null"], "enum": LOUNGE_STYLES + [None]},
        "activewearStyle": {"type": ["string", "null"], "enum": ACTIVE_STYLES + [None]},
        "footwearStyle": {"type": ["string", "null"], "enum": FOOTWEAR_STYLES + [None]},
        
        # Home Fields
        "homeCategory": {"type": ["string", "null"], "enum": HOME_CATEGORIES + [None]},
        "homeSubcategory": {"type": ["string", "null"], "enum": [sub for cat in HOME_SUBCATEGORIES.values() for sub in cat] + [None]},
        
        # Gadgets Fields
        "gadgetsCategory": {"type": ["string", "null"], "enum": GADGETS_CATEGORIES + [None]},
        "gadgetsSubcategory": {"type": ["string", "null"], "enum": [sub for cat in GADGETS_SUBCATEGORIES.values() for sub in cat] + [None]},
        
        # Outdoors Fields
        "outdoorsCategory": {"type": ["string", "null"], "enum": OUTDOORS_CATEGORIES + [None]},
        "outdoorsSubcategory": {"type": ["string", "null"], "enum": [sub for cat in OUTDOORS_SUBCATEGORIES.values() for sub in cat] + [None]},
        
        # Accessories Fields
        "accessoriesCategory": {"type": ["string", "null"], "enum": ACCESSORIES_CATEGORIES + [None]},
        "accessoriesSubcategory": {"type": ["string", "null"], "enum": [sub for cat in ACCESSORIES_SUBCATEGORIES.values() for sub in cat] + [None]},
        
        # Standard Google Fields
        "googleAgeGroup": {"type": ["string", "null"], "enum": ["newborn", "infant", "toddler", "kids", "adult", None]},
        "googlePattern": {"type": ["string", "null"], "description": "The pattern of the product (e.g. Solid, Striped, Polka Dot)."},
        "productHighlight": {"type": ["string", "null"], "description": "Short, catchy highlight feature of the product."}
    },
    "required": [
        "reasoning", "newCategorySuggestion",
        "department", "status", "intentPrimary", "seasons",
        "genderTarget", "apparelCategory",
        "topsStyle", "pantsStyle", "shortsStyle", "outerwearStyle", "hoodiesSweatersStyle", "loungewearSleepwearStyle", "activewearStyle", "footwearStyle",
        "homeCategory", "homeSubcategory",
        "gadgetsCategory", "gadgetsSubcategory",
        "outdoorsCategory", "outdoorsSubcategory",
        "accessoriesCategory", "accessoriesSubcategory",
        "googleAgeGroup", "googlePattern", "productHighlight"
    ],
    "additionalProperties": False
}
