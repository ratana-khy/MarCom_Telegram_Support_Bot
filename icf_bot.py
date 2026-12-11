import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, MessageHandler, filters

logging.basicConfig(level=logging.INFO)

# ─── CONFIG ───────────────────────────────────────────────
BOT_TOKEN = os.environ.get("BOT_TOKEN")
# ──────────────────────────────────────────────────────────

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    first_name = update.effective_user.first_name or "there"
    await update.message.reply_text(
        f"👋 Hey {first_name}! I'm the ICF Cambodia MarCom Bot.\n\n"
        f"Use /links to get all creative request forms."
    )

async def links(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🎨 Submit Graphic Request", url="https://icfcambodia.notion.site/211bd4551eaa80299f28e45bb054a79a?pvs=105")],
        [InlineKeyboardButton("📸 Submit Visual Request", url="https://icfcambodia.notion.site/281bd4551eaa80fca0e8d702d0e74a2a?pvs=105")],
        [InlineKeyboardButton("📱 Submit Social Media Request", url="https://icfcambodia.notion.site/178bd4551eaa80cfa984c6a656c72e52?pvs=105")],
        [InlineKeyboardButton("📺 Submit TV Announcement", url="https://tally.so/r/EkaL8L")],
    ]
    await update.message.reply_text(
        "📋 *ICF Cambodia — Creative & Media Requests*\n\nTap the button for what you need:",
        parse_mode="Markdown",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def welcome_new_member(update: Update, context: ContextTypes.DEFAULT_TYPE):
    for member in update.message.new_chat_members:
        if member.is_bot:
            continue
        await update.message.reply_text(
            f"👋 Welcome, {member.first_name}! Use /links to access the creative request forms."
        )

async def unknown(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Use /links to get the creative request forms.")

if __name__ == "__main__":
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("links", links))
    app.add_handler(MessageHandler(filters.StatusUpdate.NEW_CHAT_MEMBERS, welcome_new_member))
    app.add_handler(MessageHandler(filters.COMMAND, unknown))
    app.run_polling()
