# Лабораторная работа № 17
# Очистка и подготовка данных (Data Cleaning) для ИИ-моделей
import pandas as pd


def main():
    # Задание 1. Создаём грязный DataFrame: пропуски, дубликат и текст.
    data = {
        "name": ["Анна", "Борис", "Виктор", "Анна", "Дмитрий",
                 "Елена", "Борис", "Жанна", "Захар", "Ирина"],
        "age": [25, 34, None, 25, 45, 29, 34, None, 150, 31],
        "city": ["Москва", None, "Казань", "Москва", "Сочи",
                 "Москва", "Казань", "Тверь", "Омск", "Уфа"],
        "salary": [50000, 60000, 55000, 50000, 70000,
                   None, 60000, 52000, 90000, 58000],
        "experience": ["3", "5", "2", "3", "10",
                       "7", "5", None, "20", "4"],
    }
    df = pd.DataFrame(data)
    print("=== Задание 1: грязный датасет ===")
    print(df)

    # Задание 2. Считаем пропуски в каждом столбце.
    print("\n=== Задание 2: пропуски ===")
    print(df.isnull().sum())

    # Задание 3. Удаляем строки с пропуском имени или возраста.
    print("\n=== Задание 3: удаляем критичные пропуски ===")
    df = df.dropna(subset=["name", "age"])
    print(f"Осталось строк: {len(df)}")
    print(df)

    # Задание 4. Заполняем пропуск зарплаты средним.
    print("\n=== Задание 4: заполняем зарплату средним ===")
    mean_salary = df["salary"].mean()
    print(f"Средняя зарплата: {mean_salary}")
    df["salary"] = df["salary"].fillna(mean_salary)
    print(df)

    # Задание 5. Удаляем полные дубликаты.
    print("\n=== Задание 5: удаляем дубликаты ===")
    print(f"Дубликатов найдено: {df.duplicated().sum()}")
    df = df.drop_duplicates()
    print(f"Осталось строк: {len(df)}")
    print(df)

    # Задание 6. Заменяем выброс возраста медианой нормальных значений.
    print("\n=== Задание 6: выбросы — возраст больше 100 ===")
    mask = df["age"] > 100
    print("Выбросы:")
    print(df[mask])
    median_age = df.loc[~mask, "age"].median()
    print(f"Медиана без выбросов: {median_age}")
    df.loc[mask, "age"] = median_age
    print(df)

    # Задание 7. Приводим experience к числовому целому типу.
    print("\n=== Задание 7: приводим experience к числу ===")
    df["experience"] = pd.to_numeric(df["experience"], errors="coerce")
    df["experience"] = df["experience"].fillna(df["experience"].mean())
    df["experience"] = df["experience"].astype(int)
    print(df.dtypes)
    print(df)

    # Задание 8. Сохраняем очищенный датасет.
    print("\n=== Задание 8: сохраняем очищенные данные ===")
    df.to_csv("clean_data.csv", index=False, encoding="utf-8")
    print("Файл clean_data.csv сохранён.")
    print(df.info())


if __name__ == "__main__":
    main()
