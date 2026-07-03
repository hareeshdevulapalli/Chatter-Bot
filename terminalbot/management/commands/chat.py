"""Django management command that runs a ChatterBot chat session in the terminal.

Run with:
    python manage.py chat            # trains on first run only, then chats
    python manage.py chat --retrain  # wipes and re-learns the corpus first
"""
from django.conf import settings
from django.core.management.base import BaseCommand

from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer

# Words the user can type (case-insensitive) to end the conversation.
EXIT_KEYWORDS = {"exit", "quit", "bye"}


class Command(BaseCommand):
    """Implements `python manage.py chat`."""

    help = "Chat with the ChatterBot instance from the terminal."

    def add_arguments(self, parser):
        # Lets a developer wipe stale training data and relearn from scratch
        # without having to delete db.sqlite3 by hand.
        parser.add_argument(
            "--retrain",
            action="store_true",
            help="Retrain on the English corpus even if the bot already has data.",
        )

    def handle(self, *args, **options):
        # settings.CHATTERBOT (chatbot_site/settings.py) supplies the bot's name,
        # storage adapter, and logic adapters, so this stays the single source
        # of configuration truth instead of hard-coding it here.
        chat_bot = ChatBot(**settings.CHATTERBOT)

        # storage.count() reports how many statements are already learned; an
        # empty database means this is the first run, so we train once and
        # every later run reuses the same learned data instead of retraining.
        first_run = chat_bot.storage.count() == 0
        if options["retrain"] or first_run:
            self._train(chat_bot)

        self.stdout.write(self.style.SUCCESS(
            f"\n{chat_bot.name} is ready. Type 'exit', 'quit', or 'bye' to leave.\n"
        ))
        self._run_chat_loop(chat_bot)

    def _train(self, chat_bot):
        """Train the bot on ChatterBot's bundled English corpus (greetings + small talk)."""
        self.stdout.write("Training on the English corpus, this may take a moment...")
        corpus_trainer = ChatterBotCorpusTrainer(chat_bot)
        corpus_trainer.train(
            "chatterbot.corpus.english.greetings",
            "chatterbot.corpus.english.conversations",
        )
        self.stdout.write(self.style.SUCCESS("Training complete."))

    def _run_chat_loop(self, chat_bot):
        """Read one line of input at a time and print the bot's reply until the user exits."""
        while True:
            try:
                user_message = input("user: ").strip()
            except (EOFError, KeyboardInterrupt):
                # Ctrl-D / Ctrl-C should end the session quietly rather than
                # dumping a traceback in the user's terminal.
                self.stdout.write("\nGoodbye!")
                break

            if not user_message:
                continue
            if user_message.lower() in EXIT_KEYWORDS:
                self.stdout.write("bot: Goodbye!")
                break

            bot_reply = chat_bot.get_response(user_message)
            self.stdout.write(f"bot: {bot_reply}")
