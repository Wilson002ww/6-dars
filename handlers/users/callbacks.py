from telebot.types import CallbackQuery, Message
from data.loader import bot, db
from config import TEXTS
from keyboards.default import make_buttons, phone_button

REGISTER = {}


@bot.callback_query_handler(func=lambda call: call.data in ["uz", "ru", "en"])
def choose_language(call: CallbackQuery):
    chat_id = call.message.chat.id
    user_id = call.from_user.id
    lang = call.data

    db.update_lang(lang, user_id)
    bot.delete_message(chat_id, call.message.message_id)

    user = db.get_user(user_id)
    if None in user:
        text = TEXTS[lang][1]
        msg = bot.send_message(chat_id, text)
        bot.register_next_step_handler(msg, get_full_name)
    else:
        text = TEXTS[lang][5]
        buttons = TEXTS[lang][101]
        bot.send_message(chat_id, text, reply_markup=make_buttons(buttons))


def get_full_name(message: Message):
    user_id = message.from_user.id
    chat_id = message.chat.id
    lang = db.get_lang(user_id)

    if message.text:
        REGISTER[user_id] = {"full_name": message.text}
        contact_btn = phone_button(TEXTS[lang][100])
        msg = bot.send_message(chat_id, TEXTS[lang][2], reply_markup=contact_btn)
        bot.register_next_step_handler(msg, get_phone_number)
    else:
        msg = bot.send_message(chat_id, TEXTS[lang][1])
        bot.register_next_step_handler(msg, get_full_name)


def get_phone_number(message: Message):
    user_id = message.from_user.id
    chat_id = message.chat.id
    lang = db.get_lang(user_id)

    if message.contact:
        phone = message.contact.phone_number
        name = REGISTER[user_id]["full_name"]
        db.save_phone_number_and_full_name(name, phone, user_id)

        text = TEXTS[lang][3]
        buttons = TEXTS[lang][101]
        bot.send_message(chat_id, text, reply_markup=make_buttons(buttons))
    else:
        contact_btn = phone_button(TEXTS[lang][100])
        msg = bot.send_message(chat_id, TEXTS[lang][2], reply_markup=contact_btn)
        bot.register_next_step_handler(msg, get_phone_number)
