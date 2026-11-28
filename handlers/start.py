import logging
from telegram import Update
from telegram.ext import ContextTypes, ConversationHandler
from keyboards.keyboards import start_button, category_keyboard, confirm_keyboard, result_keyboard, CATEGORIES, CATEGORY_DISPLAY
from services.name_generator import generate_business_names
from database.database import get_session, save_session, clear_session

logger = logging.getLogger(__name__)

NAME, KEYWORD, CATEGORY, CONFIRM = range(4)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    clear_session(user_id)
    context.user_data.clear()
    
    welcome = (
        "👋 Welcome to PeterDesk NameGen!\n\n"
        "Create unique and professional business names in seconds. "
        "Tell us a little about your business and we'll generate names tailored to your idea.\n\n"
        "Let's get started! 🚀"
    )
    await update.message.reply_text(welcome, reply_markup=start_button())
    return ConversationHandler.END

async def start_naming_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    await query.edit_message_text("👤 What is your name?")
    return NAME

async def receive_name(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()
    if not text or len(text) > 50:
        await update.message.reply_text("Please enter a valid name (1-50 characters):")
        return NAME
    
    user_id = update.effective_user.id
    context.user_data["name"] = text
    save_session(user_id, {"name": text, "keyword": None, "category": None, "step": "keyword", "generated_names": []})
    
    await update.message.reply_text("🔹 What username or brand keyword would you like us to consider?\n\nFor example: Peter, PeterDesk, MyBeautyBrand")
    return KEYWORD

async def receive_keyword(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()
    if not text or len(text) > 30:
        await update.message.reply_text("Please enter a keyword (1-30 characters):")
        return KEYWORD
    
    user_id = update.effective_user.id
    context.user_data["keyword"] = text
    session = get_session(user_id)
    session["keyword"] = text
    session["step"] = "category"
    save_session(user_id, session)
    
    await update.message.reply_text("Select your business category:", reply_markup=category_keyboard())
    return CATEGORY

async def category_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    data = query.data
    if not data.startswith("cat_"):
        return CATEGORY
    
    idx = int(data.replace("cat_", ""))
    if idx >= len(CATEGORIES):
        return CATEGORY
    
    display = CATEGORIES[idx]
    category_name = CATEGORY_DISPLAY.get(display, "Other")
    
    user_id = update.effective_user.id
    context.user_data["category"] = category_name
    session = get_session(user_id)
    session["category"] = category_name
    session["step"] = "confirm"
    save_session(user_id, session)
    
    await query.edit_message_text(
        f"✅ Category selected: {category_name}\n\nReady to generate your business names?",
        reply_markup=confirm_keyboard()
    )
    return CONFIRM

async def generate_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    user_id = update.effective_user.id
    session = get_session(user_id)
    
    if not session.get("name") or not session.get("keyword") or not session.get("category"):
        await query.edit_message_text("⚠️ Session expired. Please /start again.")
        return ConversationHandler.END
    
    await query.edit_message_text("⏳ Creating your business names...")
    
    previous = session.get("generated_names", [])
    names = await generate_business_names(
        session["name"], session["keyword"], session["category"], previous
    )
    
    if not names:
        await query.edit_message_text("⚠️ Sorry, I couldn't generate names right now. Please try again.")
        return CONFIRM
    
    session["generated_names"] = previous + names
    save_session(user_id, session)
    
    result_text = "🎯 Here are 4 business name ideas for you:\n\n"
    for i, name in enumerate(names, 1):
        result_text += f"{i}. **{name}**\n"
    result_text += "\nChoose your favorite or generate another set.\n\n"
    result_text += "_Note: Please check trademark, domain, and social-media availability before using a business name._"
    
    await query.edit_message_text(result_text, reply_markup=result_keyboard(), parse_mode="Markdown")
    return CONFIRM

async def generate_more_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    user_id = update.effective_user.id
    session = get_session(user_id)
    previous = session.get("generated_names", [])
    
    await query.edit_message_text("⏳ Creating your business names...")
    
    names = await generate_business_names(
        session["name"], session["keyword"], session["category"], previous
    )
    
    if not names:
        await query.edit_message_text("⚠️ Sorry, I couldn't generate names right now. Please try again.")
        return CONFIRM
    
    session["generated_names"] = previous + names
    save_session(user_id, session)
    
    result_text = "🎯 Here are 4 business name ideas for you:\n\n"
    for i, name in enumerate(names, 1):
        result_text += f"{i}. **{name}**\n"
    result_text += "\nChoose your favorite or generate another set.\n\n"
    result_text += "_Note: Please check trademark, domain, and social-media availability before using a business name._"
    
    await query.edit_message_text(result_text, reply_markup=result_keyboard(), parse_mode="Markdown")
    return CONFIRM

async def new_session_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    user_id = update.effective_user.id
    clear_session(user_id)
    context.user_data.clear()
    
    await query.edit_message_text("🔄 Let's create another business name.\n\n👤 What is your name?")
    return NAME

async def back_to_keyword(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    await query.edit_message_text("🔹 What username or brand keyword would you like us to consider?")
    return KEYWORD

async def back_to_category(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    await query.edit_message_text("Select your business category:", reply_markup=category_keyboard())
    return CATEGORY
