from django.core.management.base import BaseCommand
import asyncio
import nest_asyncio
from app.internal.bot import main


class Command(BaseCommand):
    help = 'Launches Telegram bot'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.SUCCESS('Launching the bot...'))

        nest_asyncio.apply()

        asyncio.run(main())
