from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN ="8909167753:AAFIiPm-DNAiMhdLXqixrpPz-tjr1btDWGI"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Welcome to Loski Bot!\n\n"
        "I'm ready to help you. 🤖\n\n"
        "Use /help to see what I can do."
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📋 Loski Bot Commands\n\n"
        "/start - Start Loski Bot\n"
        "/help - Show available commands\n"
        "/menu - Open the main menu\n"
        "/about - About Loski Bot\n"
        "/joke - Get a random joke\n"
        "/fact - Get a random fact"
    )


async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 Loski Bot Menu\n\n"
        "📋 /help - Commands\n"
        "😂 /joke - Random joke\n"
        "💡 /fact - Random fact\n"
        "ℹ️ /about - About Loski"
    )


async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 Loski Bot\n\n"
        "Your friendly Telegram bot.\n"
        "More features coming soon! 🚀"
    )


app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("help", help_command))
app.add_handler(CommandHandler("menu", menu))
app.add_handler(CommandHandler("about", about))

print("Loski Bot is running...")

app.run_polling()
