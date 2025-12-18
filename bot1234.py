import telebot
from telebot import types
import sqlite3
name = None
balance = None
password = None

bot = telebot.TeleBot('7063148351:AAFxnVZOPg826tMfTydekTQW0ULZxGMDIqg')

@bot.message_handler(commands=['start'])
def start(message):
    conn = sqlite3.connect('itprotybot.db')
    cur = conn.cursor()

    cur.execute('CREATE TABLE IF NOT EXISTS userpeople (id int auto_increment primary key, name varchar(50), balance varchar(50))')
    conn.commit()
    cur.close()
    conn.close()

    bot.send_message(message.chat.id, 'Привет! Введите ваше имя')
    bot.register_next_step_handler(message, user_name)

def user_name(message):
    global name
    name = message.text.strip()
    bot.send_message(message.chat.id, 'Успешно зарегистрирован! Введите: Начать')
    bot.register_next_step_handler(message, bot_message)

def bot_message(message):
    global balance
    balance = 100

    conn = sqlite3.connect('itprotybot.db')
    cur = conn.cursor()

    cur.execute("INSERT INTO users (name, balance) VALUES ('%s', '%s')" % (name, balance))
    conn.commit()
    cur.close()
    conn.close()

    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    item1 = types.KeyboardButton('Клик')
    item2 = types.KeyboardButton('Баланс')
    item3 = types.KeyboardButton('Помощь')
    markup.add(item1, item2, item3)

    bot.send_message(message.chat.id, 'Выбери одно, /click', reply_markup=markup)

@bot.message_handler(content_types=['text'])
def users_message(message):
    if message.chat.type == 'private':
        if message.text == 'Баланс':
            global balance
            bot.send_message(message.chat.id, f'Баланс: {balance}')
        elif message.text == 'Клик':
            conn = sqlite3.connect('itprotybot.db')
            cur = conn.cursor()

            cur.execute('UPDATE users SET balance=balance+250 WHERE name = ?', (name,))
            conn.commit()
            cur.close()
            conn.close()

            bot.send_message(message.chat.id, 'Вы получили 250 монет!')


#@bot.message_handler(content_types=['text'])
#def users_message(message):
    #if message.text == 'Баланс':
          #  bot.send_message(message.chat.id, f'Баланс: {balance}')
        #elif message.text == 'Клик':






bot.polling(none_stop=True)
