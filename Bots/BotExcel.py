import telebot
from telebot import types
import datetime
from datetime import datetime, date, timedelta
import openpyxl as xl
from openpyxl import Workbook
from openpyxl import load_workbook
from openpyxl.styles import Font, Alignment

bot = telebot.TeleBot('7893434739:AAH4WHUkeAfFyfwmz1JCq7rfTTXqjUiHqjs')

nams = None

@bot.message_handler(commands=['start'])
def start(message):
     remove_markup = types.ReplyKeyboardRemove()
     bot.send_message(message.chat.id, 'Введите ФИО сотрудника', reply_markup=remove_markup)
     bot.register_next_step_handler(message, name)

def name(message):
     global nams
     names = message.text.title()
     nams = " ".join(names.split())
     markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
     item1 = types.KeyboardButton('Время прихода')
     item2 = types.KeyboardButton('Время ухода')
     markup.add(item1, item2)
     markup.add(types.KeyboardButton('Назад'))
     bot.send_message(message.chat.id, 'Теперь выберите что хотите сделать', reply_markup=markup)
     bot.register_next_step_handler(message, buttons)

def name_next(message):
     markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
     item1 = types.KeyboardButton('Время прихода')
     item2 = types.KeyboardButton('Время ухода')
     markup.add(item1, item2)
     markup.add(types.KeyboardButton('Назад'))
     bot.send_message(message.chat.id, 'Теперь выберите что хотите сделать', reply_markup=markup)
     bot.register_next_step_handler(message, buttons)

def buttons(message):
     if message.text == 'Время прихода':
          markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
          markup.add(types.KeyboardButton('Назад'))
          bot.send_message(message.chat.id, 'Введите время прихода в формате часы(пробел)минуты', reply_markup=markup)
          bot.register_next_step_handler(message, time_come)

     elif message.text == 'Время ухода':
          markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
          markup.add(types.KeyboardButton('Назад'))
          bot.send_message(message.chat.id, 'Введите время ухода в формате часы(пробел)минуты', reply_markup=markup)
          bot.register_next_step_handler(message, time_leave)

     elif message.text == 'Назад':
          start(message)

def time_come(message):
     if message.text == 'Назад':
          name_next(message)
     else:
          global nams
          time_comes = message.text
          time_comes1 = ':'.join(time_comes.split())
          data = date.today()
          markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
          markup.add(types.KeyboardButton('Главное меню'))
          wb = load_workbook('Users.xlsx')
          ws = wb.active
          empty_row = 1
          while ws.cell(row=empty_row, column=1).value is not None:
               empty_row += 1
          ws[f'A{empty_row}'] = f'{nams}'
          ws[f'A{empty_row}'].alignment = Alignment(horizontal='center', vertical='center')

          ws[f'B{empty_row}'] = f'{data}'
          ws[f'B{empty_row}'].alignment = Alignment(horizontal='center', vertical='center')

          ws[f'C{empty_row}'] = f'{time_comes1}'
          ws[f'C{empty_row}'].alignment = Alignment(horizontal='center', vertical='center')

          wb.save('Users.xlsx')
          bot.send_message(message.chat.id, 'Успешно добавлено!', reply_markup=markup)
          bot.register_next_step_handler(message, main)

def time_leave(message):
     if message.text == 'Назад':
          name_next(message)
          return

     global nams
     time_leaves = message.text
     time_leaves1 = ':'.join(time_leaves.split())
     markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
     markup.add(types.KeyboardButton('Главное меню'))
     wb = load_workbook('Users.xlsx')
     ws = wb.active
     search_term = nams.lower()
     found = False
     for row in range(2, ws.max_row + 1):
          cell_value = str(ws.cell(row=row, column=1).value).lower()
          if search_term == cell_value:
               time_arrival = ws[f'C{row}'].value
               ws[f'D{row}'] = time_leaves1

               try:
                    fmt = "%H:%M"
                    t1 = datetime.strptime(time_arrival, fmt)
                    t2 = datetime.strptime(time_leaves1, fmt)

                    if t2 < t1:
                         delta = (t2 + timedelta(days=1)) - t1
                         hours, remainder = divmod(delta.seconds, 3600)
                         minutes = remainder // 60

                         ws[f'E{row}'] = f"{hours:02d}:{minutes:02d}"
                    else:
                         delta = t2 - t1
                         hours, remainder = divmod(delta.seconds, 3600)
                         minutes = remainder // 60

                         ws[f'E{row}'] = f"{hours:02d}:{minutes:02d}"

               except ValueError:
                    bot.send_message(message.chat.id, 'Ошибка: неверный формат времени!', reply_markup=markup)

               ws[f'E{row}'].alignment = Alignment(horizontal='center', vertical='center')
               ws[f'D{row}'] = f'{time_leaves1}'
               ws[f'D{row}'].alignment = Alignment(horizontal='center', vertical='center')
               found = True
               break
     if found:
          wb.save('Users.xlsx')
          bot.send_message(message.chat.id, 'Успешно добавлено!', reply_markup=markup)
     else:
          markup1 = types.ReplyKeyboardMarkup(resize_keyboard=True)
          markup1.add(types.KeyboardButton('Назад'))
          bot.send_message(message.chat.id, 'Заполните сначала время прихода', reply_markup=markup1)
     bot.register_next_step_handler(message, main)

def main(message):
     if message.text == 'Главное меню':
          start(message)
     elif message.text == 'Назад':
          name_next(message)


bot.infinity_polling()

