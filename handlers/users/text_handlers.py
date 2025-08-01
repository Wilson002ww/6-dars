from telebot.types import Message
from data.loader import bot, db
from config import TEXTS
from keyboards.default import make_buttons
from keyboards.inline import lang_buttons
from .callbacks import get_full_name


@bot.message_handler(func=lambda message: message.text in TEXTS[db.get_lang(message.from_user.id)][101])
def reaction_to_packages(message: Message):
    chat_id = message.chat.id
    from_user_id = message.from_user.id
    lang = db.get_lang(from_user_id)

    if message.text in ["⚙️Settings", "⚙️Настройки", "⚙️Sozlamalar"]:
        btn_texts = TEXTS[lang][102]
        text = TEXTS[lang][6]
        msg = bot.send_message(chat_id, text,
                               reply_markup=make_buttons(btn_texts, lang=lang, back=True))
        bot.register_next_step_handler(msg, get_settings)

    elif message.text == TEXTS[lang][101][2]:
        jadval = db.get_all_excursions()
        if jadval:
            matn = ""
            for row in jadval:
                matn += row[0] + "\n---\n"
            bot.send_message(chat_id, matn)
        else:
            bot.send_message(chat_id, "Hozircha ekskursiya jadvali mavjud emas.")


def get_settings(message: Message):
    chat_id = message.chat.id
    from_user_id = message.from_user.id
    lang = db.get_lang(from_user_id)

    if message.text in ["⬅️Назад", "⬅️Back", "⬅️Ortga", "/start"]:
        btn_names = TEXTS[lang][101]
        text = TEXTS[lang][4]
        bot.send_message(chat_id, text, reply_markup=make_buttons(btn_names))
    else:
        if message.text == TEXTS[lang][102][0]:
            text = TEXTS[lang][7]
            bot.send_message(chat_id, text, reply_markup=lang_buttons())


@bot.message_handler(func=lambda message: message.text == TEXTS[db.get_lang(message.from_user.id)][102][1])
def reaction_to_re_registration(message: Message):
    chat_id = message.chat.id
    from_user_id = message.from_user.id
    lang = db.get_lang(from_user_id)
    text = TEXTS[lang][1]
    msg = bot.send_message(chat_id, text)
    bot.register_next_step_handler(msg, get_full_name)
