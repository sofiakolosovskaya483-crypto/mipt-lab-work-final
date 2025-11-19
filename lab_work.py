print("Лабораторная работа по программированию")
print("Модифицированная версия")

def calculate_sum(numbers):
    """Вычисляет сумму списка чисел"""
    return sum(numbers)

def calculate_average(numbers):
    """Вычисляет среднее значение"""
    if len(numbers) == 0:
        return 0
    return sum(numbers) / len(numbers)

def main():
    print("Основная программа")
    numbers = [1, 2, 3, 4, 5]
    
    total = calculate_sum(numbers)
    average = calculate_average(numbers)
    
    print(f"Сумма чисел: {total}")
    print(f"Среднее значение: {average}")
    
    return total, average

if __name__ == "__main__":
    main()
