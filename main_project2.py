import telebot
from telebot import types
import prjct_parc2
import pandas as pd
from settings import TG_TOKEN

bot = telebot.TeleBot(TG_TOKEN)

cityl = []
cityr = []

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    item1 = types.KeyboardButton('Узнать погоду')
    item2 = types.KeyboardButton('Сравнить')
    item3 = types.KeyboardButton('Помощь')
    markup.add(item1, item2, item3)
    bot.send_message(message.chat.id, 'Добро пожаловать!', reply_markup=markup)
    bot.register_next_step_handler(message, menu)

def start_menu(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    item1 = types.KeyboardButton('Узнать погоду')
    item2 = types.KeyboardButton('Сравнить')
    item3 = types.KeyboardButton('Помощь')
    markup.add(item1, item2, item3)
    cityr.clear()
    cityl.clear()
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
                                          '/start - Перезапуск', reply_markup=markup)
        bot.register_next_step_handler(message, start_menu)

def uw(message):
    remove_markup = types.ReplyKeyboardRemove()
    bot.send_message(message.chat.id, 'Введите город', reply_markup=remove_markup)
    bot.register_next_step_handler(message, citys)

def wdf(cities_data):
    data = []
    for city in cities_data:
        data.append({
            '🏙 Город ': city['name'],
            '🌡 Темп. ': f"{city['temp']}°",
            '😊 Ощущ.': f"{city['feels_like']}",
            '☀️ Восход': city['sunrise'],
            '🌕 Заход ': city['sunset'],
            '💨 Ветер ': f"{city['wind']}",
            '💧 Влажн. ': f"{city['humidity']}"
        })

    df = pd.DataFrame(data)
    df = df.set_index('🏙 Город ').T
    df = df.to_string(justify='center')

    return df

def citys(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    item = types.KeyboardButton('Главное меню')
    markup.add(item)

    city = message.text.strip().lower()
    ctr = city.capitalize()

    city2 = prjct_parc2.tran(city)

    if not city2:
        bot.send_message(message.chat.id, f'Произошла ошибка, попробуйте снова', reply_markup=markup)
        bot.register_next_step_handler(message, start_menu)
        return
    else:
        t, s, wt, wind, wet, sunrise, sunset, text_w = prjct_parc2.weathers(city2)
        text = (f'🏙 Город: {ctr}\n'
                f'🌡 Температура:{s + t}°\n'
                f'😊 Ощущается как:{text_w}\n'
                f'☀️ Восход: {sunrise}\n'
                f'🌕 Заход: {sunset}\n'
                f'💨 Ветер:{wind}\n'
                f'💧 Влажность:{wet}\n'
                f'📝 О погоде:{wt}\n')
        bot.send_message(message.chat.id, text, reply_markup=markup)
        bot.register_next_step_handler(message, start_menu)

def comp(message):
    city = message.text.strip().lower()
    cityy = city.capitalize()
    city = prjct_parc2.tran(city)
    if city:
        cityr.append(cityy)
        cityl.append(city)
        bot.send_message(message.chat.id, 'Введите следующий город')
        bot.register_next_step_handler(message, comped)
    else:
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        item = types.KeyboardButton('Главное меню')
        markup.add(item)
        bot.send_message(message.chat.id, 'Произошла ошибка, попробуйте снова', reply_markup=markup)
        bot.register_next_step_handler(message, start_menu)

def comped(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    item = types.KeyboardButton('Главное меню')
    markup.add(item)

    city = message.text.strip().lower()
    cityy = city.capitalize()

    city = prjct_parc2.tran(city)

    if city:
        cityl.append(city)
        cityr.append(cityy)

        cities_data = []
        for cts in cityl:
            index = cityl.index(cts)
            t, s, wt, wind, wet, sunrise, sunset, text_w = prjct_parc2.weathers(cts)
            city_data = {
                'name': cityr[index],
                'temp': s + t,
                'feels_like': text_w,
                'weather': wt,
                'wind': wind,
                'humidity': wet,
                'sunrise': sunrise,
                'sunset': sunset,
                'description': text_w
            }
            cities_data.append(city_data)
        table = wdf(cities_data)
        bot.send_message(message.chat.id, f' {table}', reply_markup=markup)
        bot.register_next_step_handler(message, start_menu)

    else:
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        item = types.KeyboardButton('Главное меню')
        markup.add(item)
        cityr.clear()
        cityl.clear()
        bot.send_message(message.chat.id, 'Произошла ошибка, попробуйте снова', reply_markup=markup)
        bot.register_next_step_handler(message, start_menu)


bot.infinity_polling()


