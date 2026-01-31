import os
import django
from asgiref.sync import sync_to_async
from telegram import Update, ReplyKeyboardMarkup, KeyboardButton
from telegram.ext import ContextTypes
from django.core.exceptions import ObjectDoesNotExist


os.environ.setdefault("DJANGO_SETTINGS_MODULE", "src.config.settings")
django.setup()


from app.internal.models.admin_user import AdminUser


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    username = update.message.from_user.username or "Unknown"
    try:
        user = await sync_to_async(AdminUser.objects.get)(telegram_user_id=user_id)
        await update.message.reply_text("You are already registered!")
    except ObjectDoesNotExist:
        user = AdminUser(telegram_user_id=user_id, username=username)
        await sync_to_async(user.save)()
        await update.message.reply_text("You are now registered!")

        button = KeyboardButton("Send phone number", request_contact=True)
        reply_markup = ReplyKeyboardMarkup([[button]], one_time_keyboard=True, resize_keyboard=True)
        await update.message.reply_text("Please share your phone number:", reply_markup=reply_markup)


async def contact_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    try:
        user = await sync_to_async(AdminUser.objects.get)(telegram_user_id=user_id)
        if update.message.contact:
            phone_number = update.message.contact.phone_number
            user.phone_number = phone_number
            await sync_to_async(user.save)()
            await update.message.reply_text("Phone number saved!")
        else:
            await update.message.reply_text("Please use the button to share your phone number.")
    except ObjectDoesNotExist:
        await update.message.reply_text("You need to start the registration first with /start")


async def set_phone(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    try:
        user = await sync_to_async(AdminUser.objects.get)(telegram_user_id=user_id)

        button = KeyboardButton("Send phone number", request_contact=True)
        reply_markup = ReplyKeyboardMarkup([[button]], one_time_keyboard=True, resize_keyboard=True)
        await update.message.reply_text("Please share your phone number:", reply_markup=reply_markup)
    except ObjectDoesNotExist:
        await update.message.reply_text("You need to start the registration first with /start")


async def me(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    try:
        user = await sync_to_async(AdminUser.objects.get)(telegram_user_id=user_id)

        response = f"Your information:\nUsername: @{user.username}\nPhone: +{user.phone_number}"
        await update.message.reply_text(response)
    except ObjectDoesNotExist:
        await update.message.reply_text("You need to start the registration first with /start")


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    help_text = (
        "Available commands:\n"
        "/start - Register and start using the bot\n"
        "/set_phone - Provide your phone number\n"
        "/me - Show your profile information\n"
        "/help - Show this help message"
    )
    await update.message.reply_text(help_text)


async def unknown_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Unknown command. Use /help to see available commands.")
