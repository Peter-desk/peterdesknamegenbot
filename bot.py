import logging
from telegram.ext import (
    Application, CommandHandler, MessageHandler, CallbackQueryHandler,
    ConversationHandler, filters
)
from config import BOT_TOKEN
from database.database import init_db
from handlers import start as start_handler
from handlers.commands import help_command, about_command, cancel_command

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logging.getLogger("httpx").setLevel(logging.WARNING)
logger = logging.getLogger(__name__)

def main():
    init_db()
    
    app = Application.builder().token(BOT_TOKEN).build()
    
    conv = ConversationHandler(
        entry_points=[
            CommandHandler("start", start_handler.start),
            CallbackQueryHandler(start_handler.start_naming_callback, pattern="^start_naming$"),
        ],
        states={
            start_handler.NAME: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, start_handler.receive_name),
            ],
            start_handler.KEYWORD: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, start_handler.receive_keyword),
                CallbackQueryHandler(start_handler.back_to_keyword, pattern="^back_to_keyword$"),
            ],
            start_handler.CATEGORY: [
                CallbackQueryHandler(start_handler.category_callback, pattern="^cat_"),
                CallbackQueryHandler(start_handler.back_to_keyword, pattern="^back_to_keyword$"),
            ],
            start_handler.CONFIRM: [
                CallbackQueryHandler(start_handler.generate_callback, pattern="^generate$"),
                CallbackQueryHandler(start_handler.generate_more_callback, pattern="^generate_more$"),
                CallbackQueryHandler(start_handler.new_session_callback, pattern="^new_session$"),
                CallbackQueryHandler(start_handler.back_to_category, pattern="^back_to_category$"),
            ],
        },
        fallbacks=[
            CommandHandler("start", start_handler.start),
            CommandHandler("cancel", cancel_command),
        ],
        allow_reentry=True,
    )
    
    app.add_handler(conv)
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("about", about_command))
    app.add_handler(CommandHandler("cancel", cancel_command))
    
    logger.info("PeterDesk NameGen bot starting...")
    app.run_polling()

if __name__ == "__main__":
    main()
