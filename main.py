
import os
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎬 Welcome to DAN AI VIDEO!\n\n"
        "Create AI videos from text prompts.\n\n"
        "🎥 Quality: 720p\n"
        "🎁 Daily Limit: 1 Video\n"
        "🌍 Access: Everyone\n\n"
        "Send /video to begin."
    )


async def video(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["waiting"] = True
    await update.message.reply_text(
        "🎥 Send your video prompt!\n\n"
        "Example:\n"
        "A cinematic sunset over a beautiful ocean."
    )


async def receive_prompt(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if context.user_data.get("waiting"):
        prompt = update.message.text
        context.user_data["waiting"] = False

        await update.message.reply_text(
            "✅ Prompt received!\n\n"
            f"Your prompt: {prompt}\n\n"
            "AI Video generation is being set up."
        )


def main():
    if not TOKEN:
        raise RuntimeError("Bot token is missing!")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("video", video))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, receive_prompt)
    )

    print("DAN AI VIDEO BOT is running!")
    app.run_polling()


if __name__ == "__main__":
    main()
