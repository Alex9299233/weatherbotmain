import pandas as pd

# Загрузка данных из CSV с использованием точки с запятой в качестве разделителя
data_file = 'data2.csv'
data = pd.read_csv(data_file, sep=';')


# Функция для получения ответа на вопрос
def get_answer(user_input):
    # Поиск ответа в таблице
    response = data[data['question'].str.lower() == user_input.lower()]

    if not response.empty:
        return response.iloc[0]['answer']
    else:
        return "Извините, я не знаю ответа на этот вопрос."


# Функция для добавления нового вопроса и ответа
def add_qa_pair(question, answer):
    global data
    new_entry = pd.DataFrame({'question': [question], 'answer': [answer]})
    data = pd.concat([data, new_entry], ignore_index=True)
    data.to_csv(data_file, sep=';', index=False)  # Сохранение с тем же разделителем
    print("Новая пара вопрос-ответ добавлена.")


# Основной цикл общения с пользователем
def chat():
    print("Здравствуйте! Какую информацию вы хотите узнать?")

    while True:
        user_input = input("Вы: ")

        if user_input.lower() in ['выход', 'стоп']:
            print("ИИ: До свидания!")
            break

        # Если пользователь хочет добавить вопрос и ответ
        if user_input.lower().startswith("добавить"):
            try:
                _, question, answer = user_input.split(',', 2)
                question = question.strip().strip('"')
                answer = answer.strip().strip('"')
                add_qa_pair(question, answer)
            except ValueError:
                print("Пожалуйста, используйте формат: добавить, \"ваш вопрос\", \"ваш ответ\"")
            continue

        answer = get_answer(user_input)
        print(f"ИИ: {answer}")


# Запуск чата
if __name__ == "__main__":
    chat()
