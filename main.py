import requests
import sys

# Функція для отримання курсу валют (реалізація взаємодії з REST API)
def get_crypto_price(crypto_id):
    # URL API (аналог кроку 3 з методички)
    url = "https://api.coingecko.com/api/v3/simple/price"
    
    # Параметри запиту
    params = {
        'ids': crypto_id,
        'vs_currencies': 'usd'
    }

    try:
        # Виконання HTTP GET запиту (аналог Unirest.get() з методички)
        response = requests.get(url, params=params)
        
        # Перевірка на успішність (код 200)
        if response.status_code == 200:
            data = response.json() # Обробка тіла відповіді
            
            # Перевірка, чи є дані про таку валюту
            if crypto_id in data:
                price = data[crypto_id]['usd']
                # Інтерактивне виведення 
                print(f"---------------------------------")
                print(f"Назва криптовалюти: {crypto_id.capitalize()}")
                print(f"Поточна ціна: ${price}")
                print(f"---------------------------------")
            else:
                print("Помилка: Криптовалюту не знайдено. Перевірте назву.")
        else:
            print(f"Помилка сервера. Код статусу: {response.status_code}")
            
    except Exception as e:
        print(f"Критична помилка: {e}")

# Головна частина програми
if __name__ == "__main__":
    print("=== HTTP Клієнт (Лабораторна №2) ===")
    while True:
        # Інтерактивне введення
        user_input = input("Введіть назву криптовалюти (наприклад bitcoin) або 'exit' для виходу: ").strip().lower()
        
        if user_input == 'exit':
            break
        
        if user_input:
            get_crypto_price(user_input)