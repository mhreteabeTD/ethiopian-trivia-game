from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update, WebAppInfo
from telegram.ext import ContextTypes

from bot.config import WEBAPP_URL

PLAY_BUTTON_TEXT = "ጨዋታ ጀምር | Play Now"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not WEBAPP_URL:
        await update.message.reply_text(
            "Web App URL is not configured. Set WEBAPP_URL in .env."
        )
        return

    keyboard = InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton(
                    text=PLAY_BUTTON_TEXT,
                    web_app=WebAppInfo(url=WEBAPP_URL),
                )
            ]
        ]
    )
    await update.message.reply_text(
        "እንኳን ደህና መጡ! | Welcome to Ethiopian Celebrity Trivia!",
        reply_markup=keyboard,
    )
