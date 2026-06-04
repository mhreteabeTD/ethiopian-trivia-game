import logging
import sys

from telegram.ext import Application, CommandHandler

from bot.config import BOT_TOKEN
from bot.handlers import start

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)


def main() -> None:
    if not BOT_TOKEN:
        print("BOT_TOKEN is not set in .env", file=sys.stderr)
        sys.exit(1)

    application = Application.builder().token(BOT_TOKEN).build()
    application.add_handler(CommandHandler("start", start))
    application.run_polling()


if __name__ == "__main__":
    main()
