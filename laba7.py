from pathlib import Path
import telebot

FAKE_TOKEN = "0000000000:FAKE_TOKEN_FOR_EXAMPLE_ONLY_ABCDEF"
TOKEN_FILE = Path.home() / "bot_secrets" / "token.txt"


def load_token() -> str:
    """Читає офіційний токен з іншої папки, а якщо файлу немає — повертає фейковий."""
    if TOKEN_FILE.exists():
        token = TOKEN_FILE.read_text(encoding="utf-8").strip()
        if token:
            return token
    return FAKE_TOKEN


TOKEN = load_token()
bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands=["start"])
def send_welcome(message):
    bot.reply_to(message, "Привіт! Напиши мені щось, і я повторю.")


@bot.message_handler(func=lambda message: True)
def echo_all(message):
    if message.text:
        bot.send_message(message.chat.id, message.text)
    else:
        bot.copy_message(message.chat.id, message.chat.id, message.message_id)


if __name__ == "__main__":
    bot.infinity_polling()
