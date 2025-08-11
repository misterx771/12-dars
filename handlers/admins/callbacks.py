from loader import bot, db, IMAGES_DIR
from config import ADMIN_ID, LANGS
import os
from telebot.types import InputFile


@bot.message_handler(func=lambda m: m.from_user.id == ADMIN_ID and m.text == "➕ Janr qo'sh")
def ask_genre(m):
    lang = db.get_user_lang(m.from_user.id) or 'uz'
    bot.send_message(m.chat.id, LANGS[lang]["enter_genre_name"])
    bot.register_next_step_handler(m, save_genre)


def save_genre(m):
    name = m.text.strip()
    db.add_genre(name, name, name)  # Same name for all languages for simplicity
    lang = db.get_user_lang(m.from_user.id) or 'uz'
    bot.send_message(m.chat.id, LANGS[lang]["genre_added"])


@bot.message_handler(func=lambda m: m.from_user.id == ADMIN_ID and m.text == "➕ Kitob qo'sh")
def ask_book_title(m):
    lang = db.get_user_lang(m.from_user.id) or 'uz'
    bot.send_message(m.chat.id, LANGS[lang]["enter_book_title"])
    bot.register_next_step_handler(m, ask_book_desc)


def ask_book_desc(m):
    title = m.text.strip()
    lang = db.get_user_lang(m.from_user.id) or 'uz'
    bot.send_message(m.chat.id, LANGS[lang]["enter_book_desc"])
    bot.register_next_step_handler(m, lambda msg: ask_book_price(msg, title))


def ask_book_price(m, title):
    description = m.text.strip()
    lang = db.get_user_lang(m.from_user.id) or 'uz'
    bot.send_message(m.chat.id, LANGS[lang]["enter_book_price"])
    bot.register_next_step_handler(m, lambda msg: ask_book_image(msg, title, description))


def ask_book_image(m, title, description):
    price = m.text.strip()
    lang = db.get_user_lang(m.from_user.id) or 'uz'
    bot.send_message(m.chat.id, LANGS[lang]["enter_book_image"])
    bot.register_next_step_handler(m, lambda msg: save_book_image(msg, title, description, price))


def save_book_image(m, title, description, price):
    image_path = ""
    if m.content_type == "photo":
        file_info = bot.get_file(m.photo[-1].file_id)
        downloaded = bot.download_file(file_info.file_path)
        fname = f"{m.message_id}_{file_info.file_path.split('/')[-1]}"
        path = os.path.join(IMAGES_DIR, fname)

        with open(path, 'wb') as f:
            f.write(downloaded)
        image_path = fname
    else:
        image_path = m.text.strip()

    genres = db.get_genres()
    if not genres:
        lang = db.get_user_lang(m.from_user.id) or 'uz'
        bot.send_message(m.chat.id, LANGS[lang]["no_genres"])
        return

    lst = "\n".join([f"{g[0]} - {g[1]}" for g in genres])
    lang = db.get_user_lang(m.from_user.id) or 'uz'
    bot.send_message(m.chat.id, LANGS[lang]["enter_book_genre"] + "\n" + lst)
    bot.register_next_step_handler(m, lambda msg: final_save_book(msg, title, description, price, image_path))


def final_save_book(m, title, description, price, image_path):
    try:
        gid = int(m.text.strip())
    except:
        lang = db.get_user_lang(m.from_user.id) or 'uz'
        bot.send_message(m.chat.id, LANGS[lang]["invalid_id"])
        return

    db.add_book(gid, title, title, title, description, description, description, price, image_path)
    lang = db.get_user_lang(m.from_user.id) or 'uz'
    bot.send_message(m.chat.id, LANGS[lang]["book_added"])


@bot.message_handler(func=lambda m: m.from_user.id == ADMIN_ID and m.text == "➖ Janr o'chir")
def ask_delete_genre(m):
    genres = db.get_genres()
    if not genres:
        lang = db.get_user_lang(m.from_user.id) or 'uz'
        bot.send_message(m.chat.id, LANGS[lang]["no_genres"])
        return

    lst = "\n".join([f"{g[0]} - {g[1]}" for g in genres])
    bot.send_message(m.chat.id, "O'chirish uchun id yuboring:\n" + lst)
    bot.register_next_step_handler(m, delete_genre)


def delete_genre(m):
    try:
        gid = int(m.text.strip())
    except:
        lang = db.get_user_lang(m.from_user.id) or 'uz'
        bot.send_message(m.chat.id, LANGS[lang]["invalid_id"])
        return

    db.delete_genre(gid)
    lang = db.get_user_lang(m.from_user.id) or 'uz'
    bot.send_message(m.chat.id, LANGS[lang]["delete_genre"])


@bot.message_handler(func=lambda m: m.from_user.id == ADMIN_ID and m.text == "➖ Kitob o'chir")
def ask_delete_book(m):
    books = db.get_all_books()
    if not books:
        lang = db.get_user_lang(m.from_user.id) or 'uz'
        bot.send_message(m.chat.id, LANGS[lang]["no_books"])
        return

    lst = "\n".join([f"{b[0]} - {b[1]}" for b in books])
    bot.send_message(m.chat.id, "O'chirish uchun id yuboring:\n" + lst)
    bot.register_next_step_handler(m, delete_book)


def delete_book(m):
    try:
        bid = int(m.text.strip())
    except:
        lang = db.get_user_lang(m.from_user.id) or 'uz'
        bot.send_message(m.chat.id, LANGS[lang]["invalid_id"])
        return

    db.delete_book(bid)
    lang = db.get_user_lang(m.from_user.id) or 'uz'
    bot.send_message(m.chat.id, LANGS[lang]["delete_book"])