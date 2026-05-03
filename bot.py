from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

# 🔐 HARD CODED TOKEN
TOKEN = "AAGHcOr6XP0bpUaJeIzXCjm7LNWuLS6GkKw"

count = 1

def format_email(num):
    # dynamic zero system
    if num < 100:
        return f"abhi{num:02d}@1secmail.com"
    else:
        return f"abhi{num:03d}@1secmail.com"

# 📌 /start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📧 Generate Email", callback_data="gen_email")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        "Click button to generate temp email 👇",
        reply_markup=reply_markup
    )

# 📌 Button click handler
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global count

    query = update.callback_query
    await query.answer()

    if query.data == "gen_email":
        email = format_email(count)
        count += 1

        await query.edit_message_text(
            f"📧 Generated Email:\n\n{email}"
        )

# 📌 /about command
async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 Bot created by Researcher Yuvi\n\n"
        "Use for ethical purposes only ⚠️\n\n"
        "🔗 LinkedIn:\nhttps://www.linkedin.com/in/researcher-yuvi/"
    )

# 🚀 RUN BOT
app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("about", about))
app.add_handler(CallbackQueryHandler(button_handler))

print("Bot running...")
app.run_polling()