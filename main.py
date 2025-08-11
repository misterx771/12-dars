from loader import bot
import handlers.users.commands
import handlers.users.callbacks
import handlers.admins.commands
import handlers.admins.callbacks

if __name__ == "__main__":
    print("Bot is running...")
    bot.infinity_polling()