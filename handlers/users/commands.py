from loader import bot, db
from buttons.inline import language_buttons
from config import LANGS

@bot.message_handler(commands=['start'])
def start_handler(message):
    user = message.from_user
    db.add_user(user.id)
    lang = db.get_user_lang(user.id) or 'uz'
    bot.send_message(message.chat.id, LANGS[lang]["choose_lang"], reply_markup=language_buttons())