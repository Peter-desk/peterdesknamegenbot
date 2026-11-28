from telegram import InlineKeyboardButton, InlineKeyboardMarkup

CATEGORIES = [
    "👗 Fashion & Clothing", "🍔 Food & Restaurant", "💄 Beauty & Cosmetics",
    "💻 Technology & Software", "🏠 Real Estate", "🚗 Automotive",
    "📦 Logistics & Delivery", "🛍️ E-commerce & Retail", "💰 Finance & Investment",
    "🏋️ Health & Fitness", "🎓 Education & Training", "✈️ Travel & Tourism",
    "📱 Digital Marketing", "🏢 Consulting & Professional Services",
    "🧴 Health & Personal Care", "🏗️ Construction", "🌾 Agriculture & Farming",
    "🎨 Creative & Media", "🐾 Pets & Animals", "💍 Jewelry & Accessories",
    "⚡ Other"
]

CATEGORY_DISPLAY = {
    "👗 Fashion & Clothing": "Fashion & Clothing",
    "🍔 Food & Restaurant": "Food & Restaurant",
    "💄 Beauty & Cosmetics": "Beauty & Cosmetics",
    "💻 Technology & Software": "Technology & Software",
    "🏠 Real Estate": "Real Estate",
    "🚗 Automotive": "Automotive",
    "📦 Logistics & Delivery": "Logistics & Delivery",
    "🛍️ E-commerce & Retail": "E-commerce & Retail",
    "💰 Finance & Investment": "Finance & Investment",
    "🏋️ Health & Fitness": "Health & Fitness",
    "🎓 Education & Training": "Education & Training",
    "✈️ Travel & Tourism": "Travel & Tourism",
    "📱 Digital Marketing": "Digital Marketing",
    "🏢 Consulting & Professional Services": "Consulting & Professional Services",
    "🧴 Health & Personal Care": "Health & Personal Care",
    "🏗️ Construction": "Construction",
    "🌾 Agriculture & Farming": "Agriculture & Farming",
    "🎨 Creative & Media": "Creative & Media",
    "🐾 Pets & Animals": "Pets & Animals",
    "💍 Jewelry & Accessories": "Jewelry & Accessories",
    "⚡ Other": "Other"
}

def start_button():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🚀 Start Naming", callback_data="start_naming")]
    ])

def category_keyboard():
    keyboard = []
    row = []
    for i, cat in enumerate(CATEGORIES):
        row.append(InlineKeyboardButton(cat, callback_data=f"cat_{i}"))
        if len(row) == 2:
            keyboard.append(row)
            row = []
    if row:
        keyboard.append(row)
    keyboard.append([InlineKeyboardButton("⬅️ Back", callback_data="back_to_keyword")])
    return InlineKeyboardMarkup(keyboard)

def confirm_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("✨ Generate Business Names", callback_data="generate")],
        [InlineKeyboardButton("⬅️ Back", callback_data="back_to_category")]
    ])

def result_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🔄 Generate Another 4", callback_data="generate_more")],
        [InlineKeyboardButton("🆕 New Business Name", callback_data="new_session")]
    ])
