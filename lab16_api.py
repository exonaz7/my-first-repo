# Лабораторная работа № 16
# Сбор и хранение данных для ИИ: работа с API и форматами
import json
import os
from datetime import datetime
import pandas as pd
import requests

URL = "https://jsonplaceholder.typicode.com/users"
DATA_DIR = "data"

MOCK_USERS = [
    {"id": 1, "name": "Leanne Graham", "username": "Bret",
     "email": "leanne@example.com", "phone": "1-770-736-8031",
     "website": "hildegard.org", "address": {"city": "Gwenborough"}},
    {"id": 2, "name": "Ervin Howell", "username": "Antonette",
     "email": "ervin@example.com", "phone": "010-692-6593",
     "website": "anastasia.net", "address": {"city": "Wisokyburgh"}},
]


def get_users(url=URL):
    """Получает пользователей через API; при недоступности использует mock."""
    try:
        response = requests.get(url, timeout=10)
        print("Статус-код:", response.status_code)
        response.raise_for_status()
        return response.json()
    except (requests.RequestException, ValueError) as error:
        print("API недоступно, используем локальные данные:", error)
        return MOCK_USERS.copy()


def fetch_and_backup(url, folder=DATA_DIR):
    """Делает GET-запрос, сохраняет JSON с датой и возвращает DataFrame."""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
    except (requests.RequestException, ValueError) as error:
        print("Не удалось получить данные API, используем mock:", error)
        data = MOCK_USERS.copy()

    stamp = datetime.now().strftime("%Y-%m-%d")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, f"users_{stamp}.json")
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)
    print("Бэкап сохранён:", path)
    return pd.DataFrame(data)


def main():
    # Задание 1. Первый GET-запрос и проверка статус-кода.
    print("=== Задание 1: GET-запрос ===")
    data = get_users(URL)
    print("Получено записей:", len(data))

    # Задание 2. Разбор JSON: имена, email и вложенный город.
    print("\n=== Задание 2: пользователи ===")
    print("Всего пользователей:", len(data))
    for user in data:
        print(user.get("name", "нет имени"), "-", user.get("email", "нет email"))
    if data:
        print("Город первого пользователя:",
              data[0].get("address", {}).get("city", "нет города"))

    # Задание 3. DataFrame и плоские колонки.
    print("\n=== Задание 3: DataFrame ===")
    df = pd.DataFrame(data)
    columns = ["id", "name", "username", "email", "phone", "website"]
    df = df.reindex(columns=columns)
    print(df.head())

    # Задание 4. Сохранение CSV и JSON в data/.
    print("\n=== Задание 4: CSV и JSON ===")
    os.makedirs(DATA_DIR, exist_ok=True)
    df.to_csv(os.path.join(DATA_DIR, "users.csv"), index=False, encoding="utf-8")
    with open(os.path.join(DATA_DIR, "users.json"), "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)
    print("Файлы сохранены:", sorted(os.listdir(DATA_DIR)))

    # Задание 5. Искусственно добавляем пропуск и дубликат.
    print("\n=== Задание 5: пропуски и дубликаты ===")
    dirty = [dict(user) for user in data]
    if dirty:
        dirty[0]["email"] = None
        dirty.append(dirty[1].copy() if len(dirty) > 1 else dirty[0].copy())
    df_dirty = pd.DataFrame(dirty).reindex(columns=["id", "name", "email"])
    print("Пропуски по колонкам:")
    print(df_dirty.isnull().sum())
    print("Найдено дубликатов:", df_dirty.duplicated().sum())

    # Задание 6. Функция бэкапа с датой в имени.
    print("\n=== Задание 6: резервная копия ===")
    backup_df = fetch_and_backup(URL, DATA_DIR)
    print("Строк в DataFrame из бэкапа:", len(backup_df))


if __name__ == "__main__":
    main()
