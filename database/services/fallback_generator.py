import random

CATEGORY_WORDS = {
    "Fashion & Clothing": ["Style", "Thread", "Wear", "Mode", "Chic", "Vogue", "Lux", "Trend"],
    "Food & Restaurant": ["Bite", "Taste", "Feast", "Flavor", "Plate", "Crave", "Kitchen", "Grill"],
    "Beauty & Cosmetics": ["Glow", "Luxe", "Pure", "Bloom", "Radiance", "Silk", "Dew", "Aura"],
    "Technology & Software": ["Byte", "Logic", "Core", "Stack", "Sync", "Pulse", "Nexus", "Cloud"],
    "Real Estate": ["Estate", "Haven", "Nest", "Key", "Domain", "Lot", "Home", "Realty"],
    "Automotive": ["Drive", "Auto", "Motor", "Gear", "Speed", "Wheel", "Turbo", "Ride"],
    "Logistics & Delivery": ["Ship", "Route", "Move", "Cargo", "Swift", "Track", "Transit", "Relay"],
    "E-commerce & Retail": ["Cart", "Shop", "Market", "Store", "Buy", "Trade", "Retail", "Bazaar"],
    "Finance & Investment": ["Capital", "Wealth", "Fund", "Asset", "Vault", "Trust", "Ledger", "Coin"],
    "Health & Fitness": ["Fit", "Vital", "Strength", "Pulse", "Core", "Active", "Peak", "Health"],
    "Education & Training": ["Learn", "Skill", "Academy", "Scholar", "Mentor", "Study", "Path", "Wise"],
    "Travel & Tourism": ["Wander", "Voyage", "Trip", "Journey", "Explore", "Globe", "Nomad", "Roam"],
    "Digital Marketing": ["Reach", "Click", "Boost", "Viral", "Grow", "Engage", "Signal", "Traffic"],
    "Consulting & Professional Services": ["Advisor", "Strategy", "Insight", "Guide", "Pro", "Solve", "Bridge", "Focus"],
    "Health & Personal Care": ["Care", "Pure", "Wellness", "Gentle", "Renew", "Balance", "Serene", "Thrive"],
    "Construction": ["Build", "Struct", "Solid", "Craft", "Frame", "Ground", "Forge", "Base"],
    "Agriculture & Farming": ["Harvest", "Field", "Grow", "Seed", "Farm", "Crop", "Soil", "Bloom"],
    "Creative & Media": ["Studio", "Canvas", "Pixel", "Story", "Vision", "Frame", "Sound", "Spark"],
    "Pets & Animals": ["Paw", "Tail", "Fur", "Critter", "Pet", "Bark", "Whisker", "Companion"],
    "Jewelry & Accessories": ["Gem", "Adorn", "Luxe", "Sparkle", "Carat", "Glint", "Finery", "Trinket"],
    "Other": ["Pro", "Prime", "Elite", "Nova", "Pinnacle", "Vertex", "Zenith", "Apex"],
}

def generate_fallback_names(user_name, keyword, category, previous_names, count=4):
    words = CATEGORY_WORDS.get(category, CATEGORY_WORDS["Other"])
    candidates = set()
    
    base = keyword if keyword else user_name
    if not base:
        base = "Brand"
    
    patterns = [
        lambda w: f"{base}{w}",
        lambda w: f"{w}{base}",
        lambda w: f"{base}{w}Co",
        lambda w: f"The{base}{w}",
        lambda w: f"{w}{base}Hub",
        lambda w: f"{base} & {w}",
        lambda w: f"{w}{base}Labs",
        lambda w: f"{base}{w}Works",
    ]
    
    attempts = 0
    while len(candidates) < count and attempts < 200:
        attempts += 1
        w = random.choice(words)
        p = random.choice(patterns)
        name = p(w)
        if name not in previous_names and name not in candidates and len(name) <= 30:
            candidates.add(name)
    
    # Fallback fill
    while len(candidates) < count:
        w = random.choice(words)
        name = f"{base}{w}{random.randint(10,99)}"
        if name not in previous_names:
            candidates.add(name)
    
    return list(candidates)[:count]
