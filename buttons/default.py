from telebot.types import ReplyKeyboardMarkup, KeyboardButton
from config import LANGS

def main_menu(lang_data):
    kb = ReplyKeyboardMarkup(resize_keyboard=True)
    kb.row(
        KeyboardButton(lang_data["books"]),
        KeyboardButton(lang_data["genres"])
    )
    kb.row(
        KeyboardButton(lang_data["settings"]),
        KeyboardButton(lang_data["back"])
    )
    return kb

def books_menu(lang_data):
    kb = ReplyKeyboardMarkup(resize_keyboard=True)
    kb.row(
        KeyboardButton(lang_data["genres"]),
        KeyboardButton(lang_data["back"])
    )
    return kb

def admin_menu(lang_data):
    kb = ReplyKeyboardMarkup(resize_keyboard=True)
    kb.row(
        KeyboardButton("➕ Janr qo'sh"),
        KeyboardButton("➕ Kitob qo'sh")
    )
    kb.row(
        KeyboardButton("➖ Janr o'chir"),
        KeyboardButton("➖ Kitob o'chir")
    )
    kb.row(
        KeyboardButton(lang_data["back"])
    )
    return kb

def settings_menu(lang_data):
    kb = ReplyKeyboardMarkup(resize_keyboard=True)
    kb.row(
        KeyboardButton(lang_data["change_lang"]),
        KeyboardButton(lang_data["back"])
    )
    return kb