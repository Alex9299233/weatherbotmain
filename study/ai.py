import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score, accuracy_score


df = pd.read_csv('restangels.csv', encoding='utf-8')
# print(df)
print("Первые 5 строк данных:")
print(df.head())
print("\nИнформация о данных:")
print(df.info())
print("\nТипы данных:")
print(df.dtypes)
print("\nОписательная статистика:")
print(df.describe())

length = df["длина"].sum()
width = df["ширина"].sum()
s = df["площадь"].sum()
lengthmean = df["длина"].mean()
widthmean = df["ширина"].mean()
smean = df["площадь"].mean()

print(f'Сумма длины: {length}')
print(f'Сумма ширины: {width}')
print(f'Сумма площади: {s}')
print(f'Средняя длины: {lengthmean}')
print(f'Средняя ширины: {widthmean}')
print(f'Средняя площади: {smean}')

X = df[["длина", "ширина"]]
Y = df["площадь"]

X_train, X_test, y_train, y_test = train_test_split(X, Y, test_size=0.1, random_state=42)

print(f'Размер обучающей выборки X данных: {X_train.shape}')
print(f'Размер тестовой выборки X данных: {X_test.shape}')

print(f'Размер обучающей выборки Y данных: {y_train.shape}')
print(f'Размер тестовой выборки Y данных: {y_test.shape}')

model = LinearRegression()

model.fit(X_train, y_train)

print("Коэффициенты (weights):", model.coef_)
print("Пересечение (intercept):", model.intercept_)

model.predict(X_test)
y_pred = model.predict(X_test)

mse = mean_squared_error(y_test, y_pred)
print(f'Среднеквадратичная ошибка(MSE): {mse: .2f}')

print("Коэффициенты (weights):", model.coef_)
print("Пересечение (intercept):", model.intercept_)

r2 = r2_score(y_test, y_pred)
print(f'R² Score: {r2: .4f}')


a = 1
while a != 0:
    print("Введите параметры прямоугольника:")

    try:
        length = float(input("Длина: "))
        width = float(input("Ширина: "))

        user_input_df = pd.DataFrame({
            "длина": [length],
            "ширина": [width]
        })

        prediction = model.predict(user_input_df)

        print(f"\n📊 Результат предсказания:")
        print(f"Длина: {length}")
        print(f"Ширина: {width}")
        print(f"🎯 Предсказанная площадь: {prediction[0]:.2f}")

        real_area = length * width
        print(f"📐 Реальная площадь: {real_area:.2f}")
        print(f"📉 Ошибка предсказания: {abs(prediction[0] - real_area):.2f}")

    except ValueError:
        print("Ошибка! Пожалуйста, вводите числовые значения.")















