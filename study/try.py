import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler, PolynomialFeatures
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.pipeline import Pipeline
import joblib
import json

# Загрузка данных (пример с недвижимостью)
data = {
    'area': [70, 85, 60, 120, 95, 150, 80, 65, 100, 130],
    'rooms': [2, 3, 1, 4, 3, 5, 2, 2, 3, 4],
    'age': [5, 10, 2, 20, 8, 25, 15, 3, 12, 18],
    'floor': [3, 5, 1, 8, 6, 12, 4, 2, 7, 9],
    'price': [5000000, 6500000, 4500000, 9000000, 7500000, 12000000, 6000000, 4800000, 8000000, 9500000]
}

df = pd.DataFrame(data)
print("Данные:")
print(df)


def exploratory_data_analysis(df, target_column='price'):
    """Полный EDA анализ"""
    print("=" * 50)
    print("ИССЛЕДОВАТЕЛЬСКИЙ АНАЛИЗ ДАННЫХ")
    print("=" * 50)

    # 1. Основная информация
    print("1. ОСНОВНАЯ ИНФОРМАЦИЯ:")
    print(f"Размер данных: {df.shape}")
    print(f"Колонки: {list(df.columns)}")
    print()

    # 2. Описательная статистика
    print("2. ОПИСАТЕЛЬНАЯ СТАТИСТИКА:")
    print(df.describe())
    print()

    # 3. Проверка пропусков
    print("3. ПРОВЕРКА ПРОПУСКОВ:")
    print(df.isnull().sum(axis=0))
    print()

    # 4. Визуализация распределений
    plt.figure(figsize=(15, 10))

    # Распределение признаков
    for i, column in enumerate(df.columns, 1):
        plt.subplot(2, 3, i)
        if df[column].dtype in ['int64', 'float64']:
            plt.hist(df[column], bins=15, alpha=0.7, edgecolor='black')
        plt.title(f'Распределение {column}')
        plt.xlabel(column)
        plt.ylabel('Частота')

    plt.tight_layout()
    plt.show()

    # 5. Матрица корреляций
    print("4. МАТРИЦА КОРРЕЛЯЦИЙ:")
    correlation_matrix = df.corr()
    print(correlation_matrix[target_column].sort_values(ascending=False))
    print()

    # Визуализация корреляций
    plt.figure(figsize=(10, 8))
    sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0)
    plt.title('Матрица корреляций')
    plt.show()

    # 6. scatter plots против целевой переменной
    plt.figure(figsize=(15, 10))
    features = [col for col in df.columns if col != target_column]

    for i, feature in enumerate(features, 1):
        plt.subplot(2, 2, i)
        plt.scatter(df[feature], df[target_column], alpha=0.7)
        plt.xlabel(feature)
        plt.ylabel(target_column)
        plt.title(f'{feature} vs {target_column}')

    plt.tight_layout()
    plt.show()


# Запускаем EDA
exploratory_data_analysis(df)


def preprocess_data(df, target_column='price'):
    """Предобработка данных для линейной регрессии"""

    # 1. Отделяем признаки и целевую переменную
    X = df.drop(columns=[target_column])
    y = df[target_column]

    # 2. Проверка на выбросы
    print("Проверка выбросов (метод IQR):")
    for column in X.columns:
        Q1 = X[column].quantile(0.25)
        Q3 = X[column].quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR

        outliers = X[(X[column] < lower_bound) | (X[column] > upper_bound)]
        print(f"{column}: {len(outliers)} выбросов")

    # 3. Нормализация/стандартизация (важно для интерпретации коэффициентов)
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    X_scaled = pd.DataFrame(X_scaled, columns=X.columns)

    print("\nДанные после стандартизации:")
    print(X_scaled.head())

    return X_scaled, y, scaler


# Предобрабатываем данные
X_processed, y, scaler = preprocess_data(df)


def train_linear_regression(X, y, test_size=0.2, random_state=42):
    """Обучение модели с полной валидацией"""

    # 1. Разделение на train/test
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state
    )

    print(f"Размеры выборок: Train {X_train.shape}, Test {X_test.shape}")

    # 2. Обучение модели
    model = LinearRegression()
    model.fit(X_train, y_train)

    # 3. Кросс-валидация
    cv_scores = cross_val_score(model, X, y, cv=5, scoring='r2')
    print(f"R² кросс-валидация: {cv_scores.mean():.3f} ± {cv_scores.std():.3f}")

    # 4. Предсказание на тесте
    y_pred = model.predict(X_test)

    # 5. Оценка качества
    mse = mean_squared_error(y_test, y_pred)
    rmse = np.sqrt(mse)
    r2 = r2_score(y_test, y_pred)

    print(f"\nМЕТРИКИ КАЧЕСТВА:")
    print(f"MSE: {mse:.2f}")
    print(f"RMSE: {rmse:.2f}")
    print(f"R²: {r2:.3f}")
    print(f"Средняя ошибка: {rmse / np.mean(y) * 100:.1f}% от средней цены")

    return model, X_test, y_test, y_pred


# Обучаем модель
model, X_test, y_test, y_pred = train_linear_regression(X_processed, y)


def analyze_results(model, X, y, y_pred, feature_names):
    """Детальный анализ результатов модели"""

    print("=" * 60)
    print("ДЕТАЛЬНЫЙ АНАЛИЗ РЕЗУЛЬТАТОВ ЛИНЕЙНОЙ РЕГРЕССИИ")
    print("=" * 60)

    # 1. Коэффициенты модели
    coefficients = pd.DataFrame({
        'Признак': ['Intercept'] + list(feature_names),
        'Коэффициент': [model.intercept_] + list(model.coef_)
    })

    print("1. КОЭФФИЦИЕНТЫ МОДЕЛИ:")
    print(coefficients)
    print()

    # 2. Интерпретация коэффициентов (после стандартизации)
    print("2. ИНТЕРПРЕТАЦИЯ (после стандартизации):")
    for i, (feature, coef) in enumerate(zip(feature_names, model.coef_)):
        print(f"• {feature}: при увеличении на 1 стандартное отклонение, цена изменяется на {coef:,.0f} руб.")
    print()

    # 3. Визуализация предсказаний vs реальные значения
    plt.figure(figsize=(12, 5))

    plt.subplot(1, 2, 1)
    plt.scatter(y_test, y_pred, alpha=0.7)
    plt.plot([y.min(), y.max()], [y.min(), y.max()], 'r--', lw=2)
    plt.xlabel('Реальные значения')
    plt.ylabel('Предсказанные значения')
    plt.title('Predicted vs Actual')

    # 4. Остатки
    residuals = y_test - y_pred

    plt.subplot(1, 2, 2)
    plt.scatter(y_pred, residuals, alpha=0.7)
    plt.axhline(y=0, color='r', linestyle='--')
    plt.xlabel('Предсказанные значения')
    plt.ylabel('Остатки')
    plt.title('Анализ остатков')

    plt.tight_layout()
    plt.show()

    # 5. Проверка нормальности остатков
    from scipy import stats
    plt.figure(figsize=(8, 6))
    stats.probplot(residuals, dist="norm", plot=plt)
    plt.title('QQ-plot остатков')
    plt.show()


# Анализируем результаты
analyze_results(model, X_processed, y, y_pred, X_processed.columns)


def check_assumptions(model, X, y):
    """Проверка основных предположений линейной регрессии"""

    y_pred = model.predict(X)
    residuals = y - y_pred

    print("=" * 50)
    print("ПРОВЕРКА ПРЕДПОЛОЖЕНИЙ ЛИНЕЙНОЙ РЕГРЕССИИ")
    print("=" * 50)

    # 1. Линейность
    print("1. ЛИНЕЙНОСТЬ:")
    print("   • Проверьте scatter plots признаков vs target")
    print("   • Если нелинейность - рассмотрите полиномиальные признаки")
    print()

    # 2. Нормальность остатков
    from scipy import stats
    stat, p_value = stats.shapiro(residuals)
    print(f"2. НОРМАЛЬНОСТЬ ОСТАТКОВ (Shapiro-Wilk): p-value = {p_value:.3f}")
    print("   • p-value > 0.05: остатки нормально распределены ✓")
    print("   • p-value <= 0.05: возможно нарушение нормальности ⚠️")
    print()

    # 3. Гомоскедастичность
    print("3. ГОМОСКЕДАСТИЧНОСТЬ:")
    print("   • Проверьте график остатков vs предсказанные значения")
    print("   • Если есть воронка - возможно гетероскедастичность ⚠️")
    print()

    # 4. Отсутствие мультиколлинеарности
    correlation_matrix = X.corr()
    high_corr = np.sum(np.abs(correlation_matrix) > 0.8, axis=0) - X.shape[1]  # исключаем диагональ
    print(f"4. МУЛЬТИКОЛЛИНЕАРНОСТЬ: {high_corr} пар с корреляцией > 0.8")
    print("   • VIF > 10 указывает на сильную мультиколлинеарность ⚠️")
    print()


# Проверяем предположения
check_assumptions(model, X_processed, y)


def improve_model(X, y):
    """Попытка улучшить модель"""

    # 1. Полиномиальные признаки
    poly = PolynomialFeatures(degree=2, include_bias=False)
    X_poly = poly.fit_transform(X)

    # 2. Обучение с полиномиальными признаками
    model_poly = LinearRegression()
    cv_scores_poly = cross_val_score(model_poly, X_poly, y, cv=5, scoring='r2')

    print("Сравнение моделей:")
    print(f"Линейная: R² CV = {cross_val_score(LinearRegression(), X, y, cv=5, scoring='r2').mean():.3f}")
    print(f"Полиномиальная (degree=2): R² CV = {cv_scores_poly.mean():.3f}")

    # Выбираем лучшую модель
    if cv_scores_poly.mean() > cross_val_score(LinearRegression(), X, y, cv=5, scoring='r2').mean():
        print("Полиномиальная модель лучше!")
        model_poly.fit(X_poly, y)
        return model_poly, poly
    else:
        print("Линейная модель достаточно хороша")
        model = LinearRegression()
        model.fit(X, y)
        return model, None


# Пробуем улучшить
best_model, transformer = improve_model(X_processed, y)


class HousePricePredictor:
    """Класс для продуктивного использования модели"""

    def __init__(self, model, scaler, feature_names):
        # Добавляем конструктор с параметрами
        self.model = model
        self.scaler = scaler
        self.feature_names = feature_names

    def predict_price(self, area, rooms, age, floor):
        """Предсказание цены для нового объекта"""
        # Создаем DataFrame с входными данными в ПРАВИЛЬНОМ ПОРЯДКЕ
        input_data = pd.DataFrame({
            'area': [area],
            'rooms': [rooms],
            'age': [age],
            'floor': [floor]
        })

        # Масштабируем данные (важно использовать тот же scaler!)
        input_scaled = self.scaler.transform(input_data)
        input_scaled = pd.DataFrame(input_scaled, columns=self.feature_names)

        # Предсказываем
        prediction = self.model.predict(input_scaled)[0]

        return prediction

    def get_feature_importance(self):
        """Важность признаков"""
        importance = pd.DataFrame({
            'Признак': self.feature_names,
            'Коэффициент': self.model.coef_,
            'Важность (abs)': np.abs(self.model.coef_)
        }).sort_values('Важность (abs)', ascending=False)

        return importance

    def predict_batch(self, data_df):
        """Предсказание для нескольких объектов"""
        # Проверяем, что колонки в правильном порядке
        data_df = data_df[self.feature_names]

        data_scaled = self.scaler.transform(data_df)
        predictions = self.model.predict(data_scaled)

        result_df = data_df.copy()
        result_df['predicted_price'] = predictions

        return result_df

    def predict_interactive(self):
        """Интерактивный ввод данных от пользователя"""
        print("🎯 ПРЕДСКАЗАНИЕ ЦЕНЫ КВАРТИРЫ")
        print("=" * 40)

        try:
            area = float(input("Площадь (м²): "))
            rooms = int(input("Количество комнат: "))
            age = int(input("Возраст дома (лет): "))
            floor = int(input("Этаж: "))

            prediction = self.predict_price(area, rooms, age, floor)

            print("\n📊 РЕЗУЛЬТАТ:")
            print(f"Параметры: {area}м², {rooms}к, {age}лет, {floor}эт.")
            print(f"Предсказанная цена: {prediction:,.0f} руб.")
            print(f"Примерно: {prediction / 1000000:.1f} млн руб.")

        except ValueError:
            print("Ошибка! Вводите числовые значения.")
        except Exception as e:
            print(f"Произошла ошибка: {e}")


# Теперь правильно создаем predictor
predictor = HousePricePredictor(model, scaler, X_processed.columns)
# Пример использования
print("ПРИМЕРЫ ПРЕДСКАЗАНИЙ:")
print(f"Квартира 80м², 3 комнаты, 5 лет, 4 этаж: {predictor.predict_price(80, 3, 5, 4):,.0f} руб.")
print(f"Квартира 120м², 4 комнаты, 10 лет, 8 этаж: {predictor.predict_price(120, 4, 10, 8):,.0f} руб. ")
# Важность признаков
print("\nВАЖНОСТЬ ПРИЗНАКОВ:")
print(predictor.get_feature_importance())
a = input('')
while a != 0:
    predictor.predict_interactive()







