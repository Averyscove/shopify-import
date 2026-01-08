from modules.processor import get_target_collections

# Mock Collection Map (Handle -> GID)
mock_map = {
    "apparel": "gid://Apparel",
    "Men": "gid://Men",
    "Women": "gid://Women",
    "men-tops": "gid://MenTops",
    "women-tops": "gid://WomenTops"
}

def test_unisex():
    data = {
        "department": "Apparel",
        "genderTarget": "Unisex",
        "apparelCategory": "Tops"
    }
    
    print("🚀 Testing Unisex Logic...")
    gids = get_target_collections(data, mock_map)
    
    print(f"Target GIDs: {gids}")
    
    # Check for Men and Women GIDs
    has_men = "gid://Men" in gids
    has_women = "gid://Women" in gids
    has_men_tops = "gid://MenTops" in gids
    has_women_tops = "gid://WomenTops" in gids
    
    if has_men and has_women:
        print("✅ Added to both Men and Women Top-Level Collections")
    else:
        print("❌ FAILED: Missing Top-Level Collections")

    if has_men_tops and has_women_tops:
        print("✅ Added to both Men-Tops and Women-Tops Subcollections")
    else:
        print("❌ FAILED: Missing Subcollections")

if __name__ == "__main__":
    test_unisex()
