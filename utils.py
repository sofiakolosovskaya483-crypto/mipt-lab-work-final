# Дополнительные утилиты для лабораторной работы

def is_prime(number):
    """Проверяет, является ли число простым"""
    if number < 2:
        return False
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return False
    return True

def factorial(n):
    """Вычисляет факториал числа"""
    if n == 0:
        return 1
    return n * factorial(n - 1)

if __name__ == "__main__":
    # Тестирование функций
    print(f"is_prime(7): {is_prime(7)}")
    print(f"is_prime(8): {is_prime(8)}")
    print(f"factorial(5): {factorial(5)}")
