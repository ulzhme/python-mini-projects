import time
import sys
#ulzhme

def countdown(seconds):
    print(f"Таймер запущен на {seconds} секунд...")
    
    while seconds > 0:
        # Форматируем время в минуты:секунды
        mins, secs = divmod(seconds, 60)
        timer_display = f"{mins:02d}:{secs:02d}"
        
        # Выводим время в одной строке, перезаписывая её
        sys.stdout.write(f"\r{timer_display}")
        sys.stdout.flush()
        
        time.sleep(1)
        seconds -= 1
        
    print("\nTime's Up! ⏰")

if __name__ == "__main__":
    try:
        user_time = int(input("Введите время для таймера в секундах: "))
        countdown(user_time)
    except ValueError:
        print("Пожалуйста, введите целое число.")