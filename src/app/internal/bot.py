import os
from telegram.ext import Application, CommandHandler, MessageHandler, filters
from dotenv import load_dotenv

from app.internal.transport.bot.handlers import (
    start,
    set_phone,
    me,
    help_command,
    contact_handler,
    unknown_command
)


load_dotenv()
TOKEN = os.getenv("TOKEN")


async def main():
    application = Application.builder().token(TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("set_phone", set_phone))
    application.add_handler(CommandHandler("me", me))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(MessageHandler(filters.CONTACT, contact_handler))

    application.add_handler(MessageHandler(filters.TEXT, unknown_command))

    await application.run_polling()


if __name__ == "__main__":
    import asyncio

    asyncio.run(main())
