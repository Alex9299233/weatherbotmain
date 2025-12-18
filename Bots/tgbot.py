import telebot
from telebot import types, TeleBot

TOKEN = '6752200014:AAGeh59hAdZT6wt_HoOo6a5tITa__ke2n4A'

bot: TeleBot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    item1 = types.KeyboardButton('Доход')
    item2 = types.KeyboardButton('Заработок')
    item3 = types.KeyboardButton('Профиль')
    item4 = types.KeyboardButton('Бонус')
    item5 = types.KeyboardButton('Баланс')
    item6 = types.KeyboardButton('Помощь')
    item7 = types.KeyboardButton('Магазин')
    item8 = types.KeyboardButton('Развлечения')
    item9 = types.KeyboardButton('Банк')

    markup.add(item1, item2, item3, item4, item5, item9, item7, item8, item6)

    bot.send_message(message.chat.id, 'Привет, это игровой бот!',
                     reply_markup=markup)

# @bot.message_handler(content_types=['text'])
# def bot_message(message):
#     if message.chat.type == 'private':
#         if message.text == 'Доход':
#             bot.send_message(message.chat.id, 'Доход: '):
#         markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
#
#         markup.add(item1, item2, item3)
#
#         elif message.text == ''




bot.polling(none_stop=True)
