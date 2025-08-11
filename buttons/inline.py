from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
from config import LANG_BUTTONS

def language_buttons():
    markup = InlineKeyboardMarkup()
    for text, code in LANG_BUTTONS:
        markup.add(InlineKeyboardButton(text, callback_data=f"lang_{code}"))
    return markup

def genres_inline(genres, lang='uz'):
    markup = InlineKeyboardMarkup()
    for gid, name_uz, name_ru, name_en in genres:
        name = name_uz if lang == 'uz' else name_ru if lang == 'ru' else name_en
        markup.add(InlineKeyboardButton(name, callback_data=f"genre_{gid}"))
    return markup

def books_inline(books, lang='uz'):
    markup = InlineKeyboardMarkup()
    for bid, name_uz, name_ru, name_en in books:
        name = name_uz if lang == 'uz' else name_ru if lang == 'ru' else name_en
        markup.add(InlineKeyboardButton(name, callback_data=f"book_{bid}"))
    return markup