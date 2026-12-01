# 💱 ETL-парсер курсов валют (Доллар и Евро)

Этот проект демонстрирует полный цикл ETL-процесса (Extract, Transform, Load) на языке Python. Скрипт автоматически скачивает актуальные курсы валют с сайта Центробанка РФ, обрабатывает их и сохраняет в базу данных PostgreSQL. Второй скрипт строит график динамики курса.

## 🚀 Функционал
*   **Extract:** Получение данных в формате JSON с открытого API ЦБ РФ.
*   **Transform:** Извлечение нужных значений (курс доллара и евро) из сложного JSON.
*   **Load:** Запись данных в базу PostgreSQL с автоматической датой и временем.
*   **Data Visualization:** Построение линейного графика изменения курса валют за все время наблюдений с помощью Matplotlib и Pandas.

## 🛠️ Стек технологий
*   **Язык:** Python 3.12
*   **База данных:** PostgreSQL
*   **Библиотеки:** `requests` (для HTTP-запросов), `psycopg2` (для БД), `pandas` (для обработки данных), `matplotlib` (для графиков), `python-dotenv` (для безопасности).

## 📦 Установка и запуск

1. **Клонируйте репозиторий:**
   ```bash
   git clone https://github.com/mzzz93271-glitch/etl.git
   cd etl

    Установите зависимости:
    bash

    pip install requests psycopg2 pandas matplotlib python-dotenv

    Настройте базу данных:

        Установите PostgreSQL и создайте базу данных (например, etl).

        Создайте таблицу, выполнив SQL-скрипт:
        sql

        CREATE TABLE bank (
            id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
            currency VARCHAR(50) NOT NULL,
            price NUMERIC(10, 4) NOT NULL,
            release_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

    Настройте переменные окружения:

        Создайте в корне проекта файл .env.

        Скопируйте туда шаблон и вставьте свой пароль:
        text

        DB_HOST=127.0.0.1
        DB_USER=postgres
        DB_PASSWORD=ваш_пароль
        DB_PORT=5432
        DB_NAME=etl

    Запустите сбор данных:
    bash

    python main.py

    (Скрипт скачает данные и запишет их в базу)

    Посмотрите график:
    bash

    python chart.py

📸 Скриншоты

<img width="1002" height="664" alt="изображение" src="https://github.com/user-attachments/assets/51cef3f0-761f-49f2-9822-8c4fbf24230c" />
