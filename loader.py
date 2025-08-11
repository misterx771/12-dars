import telebot
from config import TOKEN, DB_PATH, IMAGES_DIR, ADMIN_ID
from database.db import Database
import os

# Create necessary directories if they don't exist
os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
os.makedirs(IMAGES_DIR, exist_ok=True)

bot = telebot.TeleBot(TOKEN)
db = Database(DB_PATH)