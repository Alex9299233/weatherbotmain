import telebot
import sqlite3
import schedule
import time
from telebot import types

ADMIN_ID = 2121802079
TOKEN = '7063148351:AAFxnVZOPg826tMfTydekTQW0ULZxGMDIqg'  # Укажите здесь токен вашего бота
DATABASE = 'users.db'  # Название файла базы данных SQLite3

bot = telebot.TeleBot(TOKEN)

# Создаем таблицу в базе данных для хранения баланса пользователей
conn = sqlite3.connect(DATABASE)
cursor = conn.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS users
                  (user_id INTEGER PRIMARY KEY, balance INTEGER)''')
conn.commit()
conn.close()


@bot.message_handler(commands=['start'])
def start(message):
    chat_id = message.chat.id
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute('INSERT OR IGNORE INTO users(user_id, balance) VALUES (?, ?)', (chat_id, 0))
    conn.commit()
    conn.close()

    bot.send_message(chat_id, "Привет! Чтобы играть, напишите: Начать ")
    bot.register_next_step_handler(message, bot_button)

def bot_button(message):
    chat_id = message.chat.id
    if message.from_user.id == ADMIN_ID:
        markup_admin = types.ReplyKeyboardMarkup(resize_keyboard=True)
        item1 = types.KeyboardButton('Клик')
        item2 = types.KeyboardButton('Баланс')
        item3 = types.KeyboardButton('Помощь')
        item4 = types.KeyboardButton('Админ-панель')
        markup_admin.add(item1, item2, item3, item4)

        bot.send_message(chat_id, "Привет! Это игровой бот!", reply_markup=markup_admin)
        bot.send_message(chat_id, 'Вы вошли в админ панель. Здесь вы можете управлять данными бота.')
    else:
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        item1 = types.KeyboardButton('Клик')
        item2 = types.KeyboardButton('Баланс')
        item3 = types.KeyboardButton('Помощь')
        markup.add(item1, item2, item3)

        bot.send_message(chat_id, "Привет! Это игровой бот!", reply_markup=markup)

@bot.message_handler(commands=['shop'])
def shop(message):
    chat_id = message.chat.id
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    item1 = types.KeyboardButton('1')
    item2 = types.KeyboardButton('2')
    item3 = types.KeyboardButton('3')
    item4 = types.KeyboardButton('Назад')
    markup.add(item1, item2, item3, item4)
    bot.send_message(chat_id, "Магазин бизнесов", reply_markup=markup)

@bot.message_handler(commands=['business1'])
def business1():
    chat_id = message.chat.id
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute('SELECT balance FROM users WHERE user_id = ?', (chat_id,))
    data = cursor.fetchone()

    if data:
        new_balance = data[0] + 100
        cursor.execute('UPDATE users SET balance = ? WHERE user_id = ?', (new_balance, chat_id))
        conn.commit()

    conn.close()

    schedule.every().minute.do(business1)

    while True:
        schedule.run_pending()
        time.sleep(1)

@bot.message_handler(content_types=['text'])
def balance(message):
    if message.chat.type == 'private':
        if message.text == 'Баланс':
            chat_id = message.chat.id
            conn = sqlite3.connect(DATABASE)
            cursor = conn.cursor()

            cursor.execute('SELECT balance FROM users WHERE user_id = ?', (chat_id,))
            data = cursor.fetchone()

            if data:
                bot.send_message(chat_id, f"Ваш текущий баланс: {data[0]} монет")
            else:
                bot.send_message(chat_id, "Ваш баланс равен 0 монет. Начните зарабатывать, нажав /earn")

            conn.close()

        elif message.text == 'Клик':
            chat_id = message.chat.id
            conn = sqlite3.connect(DATABASE)
            cursor = conn.cursor()

            cursor.execute('SELECT balance FROM users WHERE user_id = ?', (chat_id,))
            data = cursor.fetchone()

            if data:
                new_balance = data[0] + 250
                cursor.execute('UPDATE users SET balance = ? WHERE user_id = ?', (new_balance, chat_id))
                conn.commit()
                bot.send_message(chat_id, "Вам начислено 250 монет!")
            else:
                bot.send_message(chat_id, "Для начала работы с балансом введите /start")

            conn.close()

        elif message.text == 'Помощь':
            chat_id = message.chat.id
            markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
            item1 = types.KeyboardButton('Назад')
            markup.add(item1)

            bot.send_message(chat_id, 'Команды бота:  /business /shop  Связь с владельцем: vladelec@gmail.com', reply_markup=markup)

        elif message.text == 'Назад':
            chat_id = message.chat.id
            markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
            item1 = types.KeyboardButton('Клик')
            item2 = types.KeyboardButton('Баланс')
            item3 = types.KeyboardButton('Помощь')
            markup.add(item1, item2, item3)

            bot.send_message(chat_id, "Главное меню: ", reply_markup=markup)

        elif message.text == 'Админ-панель':
            chat_id = message.chat.id
            markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
            item1 = types.KeyboardButton('Выдать 10000')
            item2 = types.KeyboardButton('Назад')
            markup.add(item1,item2)
            bot.send_message(chat_id, "Количество пользователей: 1 ", reply_markup=markup)

        elif message.text == 'Выдать 10000':
            chat_id = message.chat.id
            conn = sqlite3.connect(DATABASE)
            cursor = conn.cursor()

            cursor.execute('SELECT balance FROM users WHERE user_id = ?', (chat_id,))
            data = cursor.fetchone()

            if data:
                new_balance = data[0] + 10000
                cursor.execute('UPDATE users SET balance = ? WHERE user_id = ?', (new_balance, chat_id))
                conn.commit()
                bot.send_message(chat_id, "Вам начислено 10000 монет!")
            else:
                bot.send_message(chat_id, "Для начала работы с балансом введите /start")

            conn.close()

        elif message.text == '1':
            chat_id = message.chat.id
            markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
            item1 = types.KeyboardButton('Купить за 50000 монет')
            item2 = types.KeyboardButton('Отмена')
            markup.add(item1, item2)
            bot.send_photo(chat_id, 'https://i.imgur.com/ILcxCeW.jpeg', reply_markup=markup)

        elif message.text == 'Купить за 50000 монет':
            chat_id = message.chat.id
            conn = sqlite3.connect(DATABASE)
            cursor = conn.cursor()

            cursor.execute('SELECT balance FROM users WHERE user_id = ?', (chat_id,))
            data = cursor.fetchone()

            if data:
                new_balance = data[0] - 50000
                cursor.execute('UPDATE users SET balance = ? WHERE user_id = ?', (new_balance, chat_id))
                conn.commit()
                bot.send_message(chat_id, "Вы успешно купили бизнес! Напишите /business1 чтобы активировать и управлять бизнесом")
            else:
                bot.send_message(chat_id, "Для начала работы с балансом введите /start")

            conn.close()

        elif message.text == 'Отмена':
            chat_id = message.chat.id
            markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
            item1 = types.KeyboardButton('1')
            item2 = types.KeyboardButton('2')
            item3 = types.KeyboardButton('3')
            item4 = types.KeyboardButton('Назад')
            markup.add(item1, item2, item3, item4)
            bot.send_message(chat_id, "Магазин бизнесов", reply_markup=markup)


bot.polling()
