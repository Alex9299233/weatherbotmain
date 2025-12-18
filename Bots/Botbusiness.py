import telebot
import sqlite3
from telebot import types
import datetime
from datetime import UTC
import time

bot = telebot.TeleBot('7893434739:AAH4WHUkeAfFyfwmz1JCq7rfTTXqjUiHqjs')

def handle_user_registration(user_id):
    with sqlite3.connect('bussines') as conn:
        cur = conn.cursor()
        cur.execute('''CREATE TABLE IF NOT EXISTS bus (id int auto_increment primary key,
            user_id INTEGER UNIQUE NOT NULL,
            balance integer default 0,
            click integer default 0,
            business_check integer default 0,
            business_time_now TEXT,
            business_balance integer default 0
            )
            ''')
        cur.execute('SELECT 1 FROM bus WHERE user_id = ?', (user_id,))
        exists = cur.fetchone() is not None
        if not exists:
            try:
                cur.execute('INSERT INTO bus (user_id, balance, business_check) VALUES (?, ?, ?)', (user_id, 0, 0))
                conn.commit()
                return True
            except sqlite3.IntegrityError:
                pass
        return False

def get_balance(user_id):
    try:
        with sqlite3.connect('bussines') as conn:  # Подключаемся к БД
            cur = conn.cursor()  # Создаем курсор для выполнения SQL-запросов
            cur.execute('SELECT balance FROM bus WHERE user_id = ?', (user_id,))  # Выбираем баланс пользователя
            result = cur.fetchone()  # Получаем одну строку результата (или None, если пользователя нет)
            return result[0] if result else None  # Возвращаем баланс или None, если записи нет
    except Exception:
        pass

def get_click(user_id):
    try:
        with sqlite3.connect('bussines') as conn:  # Подключаемся к БД
            cur = conn.cursor()  # Создаем курсор для выполнения SQL-запросов
            cur.execute('SELECT click FROM bus WHERE user_id = ?', (user_id,))  # Выбираем баланс пользователя
            click_user = cur.fetchone()  # Получаем одну строку результата (или None, если пользователя нет)
            return click_user[0] if click_user else None  # Возвращаем баланс или None, если записи нет
    except Exception:
        pass

def get_business_check(user_id):
    try:
        with sqlite3.connect('bussines') as conn:  # Подключаемся к БД
            cur = conn.cursor()  # Создаем курсор для выполнения SQL-запросов
            cur.execute('SELECT business_check FROM bus WHERE user_id = ?', (user_id,))  # Выбираем баланс пользователя
            business_check = cur.fetchone()  # Получаем одну строку результата (или None, если пользователя нет)
            return business_check[0] if business_check else None  # Возвращаем баланс или None, если записи нет
    except Exception:
        pass

def get_business_time_now(user_id):
    try:
        with sqlite3.connect('bussines') as conn:  # Подключаемся к БД
            cur = conn.cursor()  # Создаем курсор для выполнения SQL-запросов
            cur.execute('SELECT business_time_now FROM bus WHERE user_id = ?', (user_id,))  # Выбираем баланс пользователя
            business_check = cur.fetchone()  # Получаем одну строку результата (или None, если пользователя нет)
            return business_check[0] if business_check else None  # Возвращаем баланс или None, если записи нет
    except Exception:
        pass

def get_business_balance(user_id):
    try:
        with sqlite3.connect('bussines') as conn:  # Подключаемся к БД
            cur = conn.cursor()  # Создаем курсор для выполнения SQL-запросов
            cur.execute('SELECT business_balance FROM bus WHERE user_id = ?', (user_id,))  # Выбираем баланс пользователя
            business_check = cur.fetchone()  # Получаем одну строку результата (или None, если пользователя нет)
            return business_check[0] if business_check else None  # Возвращаем баланс или None, если записи нет
    except Exception:
        pass

@bot.message_handler(commands=['start'])
def start(message):
    user_id = message.from_user.id
    is_new_user = handle_user_registration(user_id)
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton('Главное меню', callback_data='menu'))
    get_balance(user_id)
    result = get_balance(user_id)
    if is_new_user and result is not None:
        bot.send_message(message.chat.id, f'Вы успешно зарегистрированы! Ваш текущий баланс: {result}', reply_markup=markup)
    else:
        bot.send_message(message.chat.id, f'Ваш текущий баланс: {result}', reply_markup=markup)

def menu_users_reg(message):
    bot.register_next_step_handler(message, menu_users)

def menu_users(message):
    if message.text == 'Назад':
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
        item1 = types.KeyboardButton('Заработок')
        item2 = types.KeyboardButton('Бизнес')
        item3 = types.KeyboardButton('Профиль')
        item5 = types.KeyboardButton('Помощь')
        markup.add(item1, item2, item3, item5)
        bot.send_message(message.chat.id, 'Главное меню:', reply_markup=markup)
        bot.register_next_step_handler(message, menu)
    else:
        menu_users_reg(message)

def update_balance(user_id, amount):
    with sqlite3.connect('bussines') as conn:  # Подключаемся к БД
        cur = conn.cursor()  # Создаем курсор
        cur.execute('UPDATE bus SET balance = balance + ? WHERE user_id = ?', (amount, user_id))  # Обновляем баланс
        conn.commit()  # Фиксируем изменения
        return cur.rowcount > 0  # Возвращаем True, если запись обновилась

def update_click(user_id, amount):
    with sqlite3.connect('bussines') as conn:  # Подключаемся к БД
        cur = conn.cursor()  # Создаем курсор
        cur.execute('UPDATE bus SET click = click + ? WHERE user_id = ?', (amount, user_id))  # Обновляем баланс
        conn.commit()  # Фиксируем изменения
        return cur.rowcount > 0  # Возвращаем True, если запись обновилась

def update_business_check(user_id, amount):
    with sqlite3.connect('bussines') as conn:  # Подключаемся к БД
        cur = conn.cursor()  # Создаем курсор
        cur.execute('UPDATE bus SET business_check = ? WHERE user_id = ?', (amount, user_id))  # Обновляем баланс
        conn.commit()  # Фиксируем изменения
        return cur.rowcount > 0

def update_business_time_now(user_id, amount):
    try:
        with sqlite3.connect('bussines') as conn:  # Подключаемся к БД
            cur = conn.cursor()  # Создаем курсор
            cur.execute('UPDATE bus SET business_time_now = ? WHERE user_id = ?', (amount, user_id))  # Обновляем баланс
            conn.commit()  # Фиксируем изменения
            return cur.rowcount > 0
    except Exception as e:
        print(f"Ошибка при обновлении времени: {e}")
        return False

def update_business_balance(user_id, amount):
    with sqlite3.connect('bussines') as conn:  # Подключаемся к БД
        cur = conn.cursor()  # Создаем курсор
        cur.execute('UPDATE bus SET business_balance = ? WHERE user_id = ?', (amount, user_id))  # Обновляем баланс
        conn.commit()  # Фиксируем изменения
        return cur.rowcount > 0

@bot.callback_query_handler(func=lambda callback: True)
def callback_message(callback):
    if callback.data == 'menu':
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
        item1 = types.KeyboardButton('Заработок')
        item2 = types.KeyboardButton('Бизнес')
        item3 = types.KeyboardButton('Профиль')
        item5 = types.KeyboardButton('Помощь')
        markup.add(item1, item2, item3, item5)

        bot.send_message(callback.message.chat.id, 'Главное меню:', reply_markup=markup)
        bot.register_next_step_handler(callback.message, menu)

    elif callback.data == 'click':
        user_id = callback.from_user.id
        update_balance(user_id, 50)
        update_click(user_id, 1)
        click1 = get_click(user_id)
        result = get_balance(user_id)
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        item1 = types.KeyboardButton('Назад')
        markup.add(item1)
        bot.send_message(callback.message.chat.id, f'Кликер, с помощью него можно заработать немного денег. Ваш баланс: {result}', reply_markup=markup)
        markup1 = types.InlineKeyboardMarkup()
        markup1.add(types.InlineKeyboardButton('Клик', callback_data='click'))
        bot.send_message(callback.message.chat.id, f'За каждый клик вы получаете деньги. Количество кликов: {click1}', reply_markup=markup1)

    elif callback.data == 'back_menu':
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
        item1 = types.KeyboardButton('Заработок')
        item2 = types.KeyboardButton('Бизнес')
        item3 = types.KeyboardButton('Профиль')
        item5 = types.KeyboardButton('Помощь')
        markup.add(item1, item2, item3, item5)
        bot.send_message(callback.message.chat.id, 'Главное меню:', reply_markup=markup)
        bot.register_next_step_handler(callback.message, menu)

    elif callback.data == 'remove':
        user_id = callback.from_user.id
        business_balances = get_business_balance(user_id)
        if business_balances > 0:
            times = get_business_balance(user_id)
            income = times*1
            current_time = datetime.datetime.now(UTC)
            time_str = current_time.strftime("%Y-%m-%d %H:%M:%S")
            update_business_time_now(user_id, time_str)
            update_balance(user_id, income)
            bot.send_message(callback.message.chat.id, f'Поздравляю!\n'
                                                       f'Вы забрали: {income}')

        else:
            bot.send_message(callback.message.chat.id, f'Не так быстро! Попробуйте позже')

def zarabotok_users(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=1)
    item1 = types.KeyboardButton('Кликер')
    item2 = types.KeyboardButton('Назад')
    markup.add(item1, item2)
    bot.send_message(message.chat.id, 'Выберите способ заработка:', reply_markup=markup)
    bot.register_next_step_handler(message, click)

@bot.message_handler(func=lambda message: message.text == 'Назад')
def back_users(message):
    if message.text == 'Назад':
        zarabotok_users(message)

def business_sell(message):
    if message.text == 'бизнес продать':
        user_id = message.from_user.id
        update_business_check(user_id, 0)
        bot.send_message(message.chat.id, 'Ваш бизнес успешно продан!')

def business_menu(message, percent):
    user_id = message.from_user.id
    get_time_now = get_business_time_now(user_id)
    if not get_time_now:
        last_time = datetime.datetime.now(UTC)
    else:
        try:
            if isinstance(get_time_now, str):
                last_time = datetime.datetime.strptime(get_time_now, "%Y-%m-%d %H:%M:%S").replace(tzinfo=UTC)
            elif isinstance(get_time_now, (int, float)):
                if get_time_now > 0 and get_time_now < time.time() + 86400:
                    last_time = datetime.datetime.fromtimestamp(get_time_now, UTC)
                else:
                    last_time = datetime.datetime.now(UTC)
            else:
                last_time = datetime.datetime.now(UTC)
        except Exception as e:
            print(f"Ошибка преобразования времени: {e}")
            last_time = datetime.datetime.now(UTC)

    current_time = datetime.datetime.now(UTC)
    if current_time < last_time:
        last_time = current_time
    time_difference = current_time - last_time
    total_minutes = max(0, int(time_difference.total_seconds() / 60))
    income = total_minutes * percent
    update_business_balance(user_id, income)
    remove_markup = types.ReplyKeyboardRemove()
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton('Снять', callback_data='remove'))
    markup.add(types.InlineKeyboardButton('Назад', callback_data='back_menu'))
    bot.send_message(message.chat.id, 'Подождите..', reply_markup=remove_markup)
    bot.send_message(message.chat.id, 'Ваш бизнес:\n'
                                      '\n'
                                      f'Ваша прибыль: {income}\n'
                                      'Чтобы продать напиши: бизнес продать\n', reply_markup=markup)
    bot.register_next_step_handler(message, business_sell)

def menu_reg(message):
    bot.register_next_step_handler(message, menu)

def menu(message):
    if message.text == 'Заработок':
        zarabotok_users(message)

    elif message.text == 'Профиль':
        user_id = message.from_user.id
        balance = get_balance(user_id)
        remove_markup = types.ReplyKeyboardRemove()
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton('Назад', callback_data='back_menu'))
        bot.send_message(message.chat.id, 'Секундочку....', reply_markup=remove_markup)
        bot.send_message(message.chat.id, 'Ваш профиль\n'
                                          '\n'
                                          f'Имя: {message.from_user.first_name}\n'
                                          f'Баланс: {balance}\n'
                                          f'', reply_markup=markup)

    elif message.text == 'Помощь':
        remove_markup = types.ReplyKeyboardRemove()
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton('Назад', callback_data='back_menu'))
        bot.send_message(message.chat.id, 'Секундочку....', reply_markup=remove_markup)
        bot.send_message(message.chat.id, 'Помощь\n'
                                          '\n'
                                          'Вспомогательные команды:\n'
                                          f'/start - перезапустить бота\n'
                                          f'', reply_markup=markup)

    elif message.text == 'Бизнес':
        user_id = message.from_user.id
        business_check = get_business_check(user_id)
        if business_check > 0:
            if business_check == 1:
                business_menu(message, 1)

            elif business_check == 2:
                business_menu(message, 2)

            elif business_check == 3:
                business_menu(message, 4)

            elif business_check == 4:
                business_menu(message, 10)

        elif business_check == 0:
            remove_markup = types.ReplyKeyboardRemove()
            markup = types.InlineKeyboardMarkup()
            markup.add(types.InlineKeyboardButton('Назад', callback_data='back_menu'))
            bot.send_message(message.chat.id, 'Секундочку..', reply_markup=remove_markup)
            bot.send_message(message.chat.id, 'Список бизнесов\n'
                                              '\n'
                                              '1. Цена: 100 | Прибыль: 1 в минуту\n'
                                              '2. Цена: 200 | Прибыль: 2 в минуту\n'
                                              '3. Цена: 400 | Прибыль: 4 в минуту\n'
                                              '4. Цена: 1000 | Прибыль: 10 в минуту\n'
                                              'Введите: бизнес номер, чтобы купить\n'
                                              'Например: бизнес 1', reply_markup=markup)
            bot.register_next_step_handler(message, business)

    else:
        menu_reg(message)

def business(message):
    user_id = message.from_user.id
    balance = get_balance(user_id)
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton('Назад', callback_data='back_menu'))
    if message.text == 'бизнес 1':
        if balance >= 100:
            time_now = datetime.datetime.now(UTC)
            time_str = time_now.strftime("%Y-%m-%d %H:%M:%S")
            update_business_time_now(user_id, time_str)
            update_business_check(user_id, 1)
            update_balance(user_id, -100)
            bot.send_message(message.chat.id, 'Успешно куплено!', reply_markup=markup)
        else:
            bot.send_message(message.chat.id, 'Недостаточно средств', reply_markup=markup)

    elif message.text == 'бизнес 2':
        if balance >= 200:
            time_now = datetime.datetime.now(UTC)
            time_str = time_now.strftime("%Y-%m-%d %H:%M:%S")
            update_business_time_now(user_id, time_str)
            update_business_check(user_id, 2)
            update_balance(user_id, -200)
            bot.send_message(message.chat.id, 'Успешно куплено!', reply_markup=markup)
        else:
            bot.send_message(message.chat.id, 'Недостаточно средств', reply_markup=markup)

    elif message.text == 'бизнес 3':
        if balance >= 200:
            time_now = datetime.datetime.now(UTC)
            time_str = time_now.strftime("%Y-%m-%d %H:%M:%S")
            update_business_time_now(user_id, time_str)
            update_business_check(user_id, 3)
            update_balance(user_id, -400)
            bot.send_message(message.chat.id, 'Успешно куплено!', reply_markup=markup)
        else:
            bot.send_message(message.chat.id, 'Недостаточно средств', reply_markup=markup)

    elif message.text == 'бизнес 4':
        if balance >= 200:
            time_now = datetime.datetime.now(UTC)
            time_str = time_now.strftime("%Y-%m-%d %H:%M:%S")
            update_business_time_now(user_id, time_str)
            update_business_check(user_id, 4)
            update_balance(user_id, -1000)
            bot.send_message(message.chat.id, 'Успешно куплено!', reply_markup=markup)
        else:
            bot.send_message(message.chat.id, 'Недостаточно средств', reply_markup=markup)

def click_reg(message):
    bot.register_next_step_handler(message, click)

def click(message):
    if message.text == 'Кликер':
        remove_markup = types.ReplyKeyboardRemove()
        bot.send_message(message.chat.id, 'Кликер, с помощью него можно заработать немного денег', reply_markup=remove_markup)
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton('Клик', callback_data='click'))
        bot.send_message(message.chat.id, 'За каждый клик вы получаете немного денег', reply_markup=markup)

    elif message.text == 'Назад':
        menu_users(message)

    else:
        click_reg(message)


bot.infinity_polling()
