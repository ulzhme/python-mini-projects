import random
import string
#ulzhme

def generate_password(length, use_numbers=True, use_symbols=True):
    # Базовые символы - буквы
    characters = string.ascii_letters
    
    # Добавляем сложность по выбору пользователя
    if use_numbers:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation
        
    # Генерируем пароль
    secure_password = ''.join(random.choice(characters) for _ in range(length))
    return secure_password

if __name__ == "__main__":
    print("--- Умный Генератор Паролей ---")
    try:
        length = int(input("Введите желаемую длину пароля: "))
        inc_numbers = input("Включить цифры? (y/n): ").lower() == 'y'
        inc_symbols = input("Включить спецсимволы? (y/n): ").lower() == 'y'
        
        result = generate_password(length, inc_numbers, inc_symbols)
        print(f"\nВаш безопасный пароль: {result}")
    except ValueError:
        print("Пожалуйста, введите корректное число для длины.")