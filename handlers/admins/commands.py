from loader import bot, db
from config import ADMIN_ID, LANGS
from buttons.default import admin_menu

@bot.message_handler(commands=['admin'])
def admin_cmd(message):
    if message.from_user.id != ADMIN_ID:
        lang = db.get_user_lang(message.from_user.id) or 'uz'
        bot.send_message(message.chat.id, LANGS[lang]["no_permission"])
        return
    lang = db.get_user_lang(message.from_user.id) or 'uz'
    bot.send_message(message.chat.id, LANGS[lang]["admin_panel"], reply_markup=admin_menu(LANGS[lang]))