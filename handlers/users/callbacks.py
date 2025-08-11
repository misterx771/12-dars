from loader import bot, db
from buttons.inline import genres_inline, books_inline, language_buttons
from buttons.default import main_menu, books_menu, settings_menu
from config import LANGS


@bot.callback_query_handler(func=lambda call: call.data.startswith("lang_"))
def lang_choose(call):
    code = call.data.split("_", 1)[1]
    db.update_language(call.from_user.id, code)
    lang_data = LANGS[code]
    try:
        bot.delete_message(call.message.chat.id, call.message.message_id)
    except Exception:
        pass
    bot.send_message(call.message.chat.id, lang_data["welcome"], reply_markup=main_menu(lang_data))


@bot.message_handler(func=lambda m: True)
def text_router(message):
    user_id = message.from_user.id
    lang = db.get_user_lang(user_id) or 'uz'
    lang_data = LANGS[lang]
    text = message.text

    if text == lang_data["books"]:
        bot.send_message(message.chat.id, lang_data["books"], reply_markup=books_menu(lang_data))
        return

    if text == lang_data["genres"]:
        genres = db.get_genres()
        if not genres:
            bot.send_message(message.chat.id, lang_data["no_genres"])
            return
        bot.send_message(message.chat.id, lang_data["genres"],
                         reply_markup=genres_inline(genres, lang))
        return

    if text == lang_data["settings"]:
        bot.send_message(message.chat.id, lang_data["settings"],
                         reply_markup=settings_menu(lang_data))
        return

    if text == lang_data["change_lang"]:
        bot.send_message(message.chat.id, lang_data["choose_lang"],
                         reply_markup=language_buttons())
        return

    if text == lang_data["back"]:
        bot.send_message(message.chat.id, lang_data["main_menu"],
                         reply_markup=main_menu(lang_data))
        return


@bot.callback_query_handler(func=lambda call: call.data.startswith("genre_"))
def show_genre_books(call):
    genre_id = int(call.data.split("_")[1])
    lang = db.get_user_lang(call.from_user.id) or 'uz'
    books = db.get_books_by_genre(genre_id)

    if not books:
        bot.answer_callback_query(call.id, LANGS[lang]["no_books"])
        return

    bot.send_message(call.message.chat.id, LANGS[lang]["books"],
                     reply_markup=books_inline(books, lang))


@bot.callback_query_handler(func=lambda call: call.data.startswith("book_"))
def show_book(call):
    book_id = int(call.data.split("_")[1])
    lang = db.get_user_lang(call.from_user.id) or 'uz'
    book = db.get_book(book_id)

    if not book:
        bot.answer_callback_query(call.id, LANGS[lang]["no_books"])
        return
    name = book[0] if lang == 'uz' else book[1] if lang == 'ru' else book[2]
    desc = book[3] if lang == 'uz' else book[4] if lang == 'ru' else book[5]
    price = book[6]
    photo = book[7]
    genre = book[8] if lang == 'uz' else book[9] if lang == 'ru' else book[10]

    caption = f"📖 {name}\n\n{desc}\n\n💵 {LANGS[lang]['enter_book_price'].split(':')[0]}: {price}\n📂 {LANGS[lang]['genres'].split(' ')[1]}: {genre}"

    try:
        if photo.startswith(('http://', 'https://')):
            bot.send_photo(call.message.chat.id, photo, caption=caption)
        else:
            from telebot.types import InputFile
            import os
            photo_path = os.path.join('images', photo)
            with open(photo_path, 'rb') as img:
                bot.send_photo(call.message.chat.id, InputFile(img), caption=caption)
    except Exception as e:
        bot.send_message(call.message.chat.id, caption)