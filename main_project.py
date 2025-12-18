import telebot
from telebot import types
import prjct_parc

bot = telebot.TeleBot('8215365025:AAGBSl7WNLR8JpLVz8Cy7WDMDcRkbAO8aGc')

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    item1 = types.KeyboardButton('Узнать погоду')
    item2 = types.KeyboardButton('Сравнить')
    item3 = types.KeyboardButton('Помощь')
    markup.add(item1, item2, item3)
    bot.send_message(message.chat.id, 'Добро пожаловать!', reply_markup=markup)
    bot.register_next_step_handler(message, menu)

def uw(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    item1 = types.KeyboardButton('Горожанин')
    item2 = types.KeyboardButton('Спортсмен')
    item3 = types.KeyboardButton('Дачник')
    item4 = types.KeyboardButton('Рыбак')
    markup.add(item1, item2, item3, item4)
    bot.send_message(message.chat.id, 'Выберите режим', reply_markup=markup)
    bot.register_next_step_handler(message, findw)

def start_menu(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    item1 = types.KeyboardButton('Узнать погоду')
    item2 = types.KeyboardButton('Сравнить')
    item3 = types.KeyboardButton('Помощь')
    markup.add(item1, item2, item3)
    bot.send_message(message.chat.id, 'Главное меню:', reply_markup=markup)
    bot.register_next_step_handler(message, menu)

def menu(message):
    if message.text == 'Узнать погоду':
        uw(message)

    elif message.text == 'Сравнить':
        remove_markup = types.ReplyKeyboardRemove()
        bot.send_message(message.chat.id, 'Введите город', reply_markup=remove_markup)
        bot.register_next_step_handler(message, comp)

    elif message.text == 'Помощь':
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        item1 = types.KeyboardButton('Главное меню')
        markup.add(item1)
        bot.send_message(message.chat.id, 'Основные команды: \n'
                                          '/start', reply_markup=markup)
        bot.register_next_step_handler(message, start_menu)

def findw(message):
    remove_markup = types.ReplyKeyboardRemove()
    if message.text == 'Горожанин':
        bot.send_message(message.chat.id, 'Напишите название города', reply_markup=remove_markup)
        bot.register_next_step_handler(message, citys)

    elif message.text == 'Спортсмен':
        bot.send_message(message.chat.id, 'Напишите название города', reply_markup=remove_markup)
        bot.register_next_step_handler(message, sport)

    elif message.text == 'Дачник':
        bot.send_message(message.chat.id, 'Напишите название города', reply_markup=remove_markup)
        bot.register_next_step_handler(message, dacha)

    elif message.text == 'Рыбак':
        bot.send_message(message.chat.id, 'Напишите название города', reply_markup=remove_markup)
        bot.register_next_step_handler(message, fish)

def citys(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    item = types.KeyboardButton('Главное меню')
    markup.add(item)
    city = message.text
    t, s, wt, wind, wet, sunrise, sunset, text_w = prjct_parc.sity(city)
    bot.send_message(message.chat.id, f'Погода в.....{s}{t}, {wind}, {wet}, {wt}', reply_markup=markup)
    bot.register_next_step_handler(message, start_menu)

def sport(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    item = types.KeyboardButton('Главное меню')
    markup.add(item)
    city = message.text
    t, w = prjct_parc.sports(city)
    bot.send_message(message.chat.id, f'Погода в.....', reply_markup=markup)
    bot.register_next_step_handler(message, start_menu)

def dacha(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    item = types.KeyboardButton('Главное меню')
    markup.add(item)
    text = message.text
    print(text)
    bot.send_message(message.chat.id, 'Погода в.....', reply_markup=markup)
    bot.register_next_step_handler(message, start_menu)

def fish(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    item = types.KeyboardButton('Главное меню')
    markup.add(item)
    text = message.text
    print(text)
    bot.send_message(message.chat.id, 'Погода в.....', reply_markup=markup)
    bot.register_next_step_handler(message, start_menu)

def comp(message):
    text = message.text
    print(text)
    bot.send_message(message.chat.id, 'Ведите следующий город(а)')
    bot.register_next_step_handler(message, comped)

def comped(message):
    if message.text == 'Сравнить':
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        item = types.KeyboardButton('Главное меню')
        markup.add(item)
        bot.send_message(message.chat.id, 'Итог ...........', reply_markup=markup)
        bot.register_next_step_handler(message, start_menu)

    else:
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        item = types.KeyboardButton('Сравнить')
        markup.add(item)
        text = message.text
        print(text)
        bot.send_message(message.chat.id, 'Чтобы сравнить нажмите', reply_markup=markup)
        bot.register_next_step_handler(message, comped)


bot.infinity_polling()
