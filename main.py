import psycopg2
import pandas as pd
import matplotlib.pyplot as plt
import os
from dotenv import load_dotenv

load_dotenv()

# Настройка шрифта для русского языка
plt.rcParams['font.sans-serif'] = ['Arial', 'DejaVu Sans', 'Liberation Sans']
plt.rcParams['axes.unicode_minus'] = False

def get_data():
    try:
        conn = psycopg2.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            port=os.getenv("DB_PORT"),
            dbname=os.getenv("DB_NAME")
        )
        
        # Делаем запрос: берем дату и цену для доллара
        query_usd = "SELECT release_date, price FROM bank WHERE currency = 'USD' ORDER BY release_date"
        df_usd = pd.read_sql(query_usd, conn)
        
        # То же самое для евро
        query_eur = "SELECT release_date, price FROM bank WHERE currency = 'EUR' ORDER BY release_date"
        df_eur = pd.read_sql(query_eur, conn)
        
        conn.close()
        return df_usd, df_eur
        
    except Exception as e:
        print(f"Ошибка БД: {e}")
        return None, None

def draw_chart():
    df_usd, df_eur = get_data()
    
    if df_usd is None or df_usd.empty:
        print("Нет данных для построения графика.")
        return

    plt.figure(figsize=(10, 6))
    
    # Рисуем линию для Доллара
    plt.plot(df_usd['release_date'], df_usd['price'], marker='o', label='USD (Доллар)', color='green')
    
    # Рисуем линию для Евро (если данные есть)
    if not df_eur.empty:
        plt.plot(df_eur['release_date'], df_eur['price'], marker='s', label='EUR (Евро)', color='blue')

    plt.title('Динамика курса валют к рублю')
    plt.xlabel('Дата')
    plt.ylabel('Цена (руб.)')
    plt.grid(True, linestyle='--', alpha=0.7) # Сетка
    plt.legend() # Показываем легенду (какая линия что значит)
    
    # Наклоняем даты на оси X, чтобы они не наезжали друг на друга
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    draw_chart()



# import requests
# import psycopg2

# def get_currency_rates():
#     print("Скачиваем данные с сайта ЦБ...")
#     url = "https://www.cbr-xml-daily.ru/daily_json.js"
#     response = requests.get(url)
    
#     if response.status_code == 200:
#         data = response.json()
#         return data['Valute']
#     else:
#         print(f"Ошибка скачивания: {response.status_code}")
#         return None

# def save_to_db(valutes):
#     if not valutes:
#         return

#     # ПОДКЛЮЧЕНИЕ НАПРЯМУЮ (БЕЗ .ENV) 
#     try:
#         conn = psycopg2.connect(
     
#         )
#         cursor = conn.cursor()

#         currencies_to_track = ['USD', 'EUR']

#         for curr_code in currencies_to_track:
#             if curr_code in valutes:
#                 name = curr_code
#                 price = valutes[curr_code]['Value']
                
#                 cursor.execute(
#                     "INSERT INTO bank (currency, price) VALUES (%s, %s)",
#                     (name, price)
#                 )
#                 print(f"Записано: {name} - {price} руб.")

#         conn.commit()
#         cursor.close()
#         conn.close()
#         print("Все данные успешно сохранены в базу!")

#     except Exception as e:
#         print(f"Ошибка базы данных: {e}")

# if __name__ == "__main__":
#     valutes = get_currency_rates()
#     save_to_db(valutes)
