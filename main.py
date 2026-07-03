m telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

BOT_TOKEN = "8992453346:AAFuxpnUQJ-HtdsonKWMt4hiyboiTPTDU5Q"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🏦 Bank", callback_data="bank")],
        [InlineKeyboardButton("📦 Subscriptions", callback_data="subscriptions")]
    ]

    await update.message.reply_text(
        "👋 Welcome to ALECZENDRA SHOP BOT!\n\n"
        "Fast • Secure • Reliable\n\n"
        "Please choose a category below.",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "bank":
        keyboard = [
            [InlineKeyboardButton("💳 Moniepoint Funding", callback_data="moniepoint")],
            [InlineKeyboardButton("💳 OPay Funding", callback_data="opay")],
            [InlineKeyboardButton("💳 PalmPay Funding", callback_data="palmpay")],
            [InlineKeyboardButton("💳 Kuda Funding", callback_data="kuda")],
            [InlineKeyboardButton("⬅️ Back", callback_data="home")]
        ]

        await query.edit_message_text(
            "🏦 BANK SERVICES\n\nChoose a bank:",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    elif query.data == "subscriptions":
        keyboard = [
            [InlineKeyboardButton("👑 CapCut Pro Monthly - $1.8", callback_data="capcutpro")],
            [InlineKeyboardButton("👥 CapCut Team Monthly - $2.6", callback_data="capcutteam")],
            [InlineKeyboardButton("🎵 Spotify Duo - $2.2", callback_data="spotifyduo")],
            [InlineKeyboardButton("👨‍👩‍👧 Spotify Family - $2.7", callback_data="spotifyfamily")],
            [InlineKeyboardButton("⬅️ Back", callback_data="home")]
        ]

        await query.edit_message_text(
            "📦 SUBSCRIPTIONS\n\nChoose a subscription:",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    elif query.data in ["moniepoint", "opay", "palmpay", "kuda"]:
        names = {
            "moniepoint": "Moniepoint Funding",
            "opay": "OPay Funding",
            "palmpay": "PalmPay Funding",
            "kuda": "Kuda Funding"
        }

        keyboard = [
            [InlineKeyboardButton("🛒 Order Now", url="https://t.me/Ubanbasira1")],
            [InlineKeyboardButton("📞 Contact Admin", url="https://t.me/Ubanbasira1")],
            [InlineKeyboardButton("⬅️ Back", callback_data="bank")]
        ]

        await query.edit_message_text(
            f"💳 {names[query.data]}\n\n"
            "⚡ Fast Funding Service\n"
            "💬 Click Order Now to place your order.",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    elif query.data == "capcutpro":
        await query.edit_message_text(
            "👑 CapCut Pro Monthly\n\n💲 Price: $1.8\n\nContact Admin to order."
        )

    elif query.data == "capcutteam":
        await query.edit_message_text(
            "👥 CapCut Team Monthly\n\n💲 Price: $2.6\n\nContact Admin to order."
        )

    elif query.data == "spotifyduo":
        await query.edit_message_text(
            "🎵 Spotify Duo\n\n💲 Price: $2.2\n\nContact Admin to order."
        )

    elif query.data == "spotifyfamily":
        await query.edit_message_text(
            "👨‍👩‍👧 Spotify Family\n\n💲 Price: $2.7\n\nContact Admin to order."
        )

    elif query.data == "home":
        keyboard = [
            [InlineKeyboardButton("🏦 Bank", callback_data="bank")],
            [InlineKeyboardButton("📦 Subscriptions", callback_data="subscriptions")]
        ]

        await query.edit_message_text(
            "👋 Welcome to ALECZENDRA SHOP BOT!\n\n"
            "Fast • Secure • Reliable\n\n"
            "Please choose a category below.",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )


app = Application.builder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button))

print("Bot is running...")
app.run_polling()
