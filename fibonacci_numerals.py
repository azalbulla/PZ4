import time
import sys
from functools import lru_cache


def fibonacci_iterative(n):
    """
    итеративная функция для вычисления n-го числа Фибоначчи
    """
    if n <= 0:
        return 0
    elif n == 1:
        return 1

    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


@lru_cache(maxsize=None)
def fibonacci_recursive(n):
    """
    рекурсивная функция для вычисления n-го числа Фибоначчи
    """
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)


def sum_nested_list(lst):
    """
    рекурсивная функция для подсчета суммы всех чисел в списке
    """
    total = 0
    for item in lst:
        if isinstance(item, list):
            total += sum_nested_list(item)
        else:
            total += item
    return total


if __name__ == "__main__":
    sys.setrecursionlimit(10000)

    print("Сравнение производительности функций Фибоначчи")

    n = 50

    # Итеративная версия
    start = time.perf_counter()
    fib_iter = fibonacci_iterative(n)
    time_iter = time.perf_counter() - start

    # Рекурсивная версия
    start = time.perf_counter()
    fib_rec = fibonacci_recursive(n)
    time_rec = time.perf_counter() - start

    print(f"\nИтеративная функция (n={n}):")
    print(f"Результат: {fib_iter}")
    print(f"Время: {time_iter:.6f} сек")

    print(f"\nРекурсивная функция (n={n}):")
    print(f"Результат: {fib_rec}")
    print(f"Время: {time_rec:.6f} сек")

    if fib_iter == fib_rec:
        print(f"\nОбе функции дали одинаковый результат: {fib_iter}")
    else:
        print(f"\nРезультаты различаются! Итеративная: {fib_iter}, Рекурсивная: {fib_rec}")

    if time_rec > 0:
        ratio = time_rec / time_iter
        print(f"\nРекурсивная функция в {ratio:.1f} раз медленнее итеративной")

    print("\nВычисление суммы вложенного списка")

    test_list = [1, [2, 3], [4, [5, 6]], [-1, -5], 0]
    print(f"Тестовый список: {test_list}")

    start = time.perf_counter()
    result = sum_nested_list(test_list)
    time_sum = time.perf_counter() - start

    print(f"Сумма всех чисел: {result}")
    print(f"Время: {time_sum:.6f} сек")

    expected = 1 + 2 + 3 + 4 + 5 + 6 + (-1) + (-5) + 0
    if result == expected:
        print(f"Результат верный. Ожидалось: {expected}")
    else:
        print(f"Ошибка! Ожидалось: {expected}, получено: {result}")
