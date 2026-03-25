from loader import bot
import handlers  # noqa
from telebot.custom_filters import StateFilter
from database.database import init_database


if __name__ == "__main__":
    init_database()
    bot.add_custom_filter(StateFilter(bot))
    bot.infinity_polling()

