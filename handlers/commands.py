from telegram import Update
from telegram.ext import ContextTypes
from database.database import clear_session

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📖 How PeterDesk NameGen works:\n\n"
        "1. Send /start and click 🚀 Start Naming\n"
        "2. Enter your name\n"
        "3. Enter a brand keyword (like PeterDesk)\n"
        "4. Pick a business category\n"
        "5. Get 4 unique business name ideas\n\n"
        "Use 🔄 Generate Another 4 for fresh names, or 🆕 New Business Name to start over.\n\n"
        "Commands: /start /help /about /cancel"
    )

async def about_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 PeterDesk NameGen helps you create unique, creative, and professional "
        "business names based on your name, brand keyword, and business category."
    )

async def cancel_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    clear_session(user_id)
    context.user_data.clear()
    await update.message.reply_text("❌ Session cancelled. Send /start to begin again.")
