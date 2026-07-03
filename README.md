# Terminal ChatterBot (Django)

A terminal chat client built with Django and [ChatterBot](https://pypi.org/project/ChatterBot/).
ChatterBot's learned statements are stored through Django's ORM
(`chatterbot.ext.django_chatterbot`), and the bot is trained on ChatterBot's
bundled English corpus the first time it runs.

## Project layout

- `chatbot_site/` — Django project settings (`CHATTERBOT` config lives in `chatbot_site/settings.py`).
- `terminalbot/` — Django app providing the `chat` management command (terminal client).
- `manage.py` — Django's command-line entry point.
- `requirements.txt` — pinned dependency manifest.

## Setup

```bash
python3 -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
python -m spacy download en_core_web_sm

python manage.py migrate
```

## Usage

Start chatting from the terminal:

```bash
python manage.py chat
```

The first run trains the bot on ChatterBot's English corpus (greetings and
small talk) and stores the learned statements in `db.sqlite3`; later runs
skip training and reuse that data. Force retraining with:

```bash
python manage.py chat --retrain
```

Type `exit`, `quit`, or `bye` (or press Ctrl-D) to leave the chat.

## Example session

```
user: Good morning! How are you doing?
bot: I am doing very well, thank you for asking.
user: You're welcome.
bot: Do you like hats?
```
