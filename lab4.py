import time
import string
from functools import wraps, reduce
from typing import Iterable, List, Dict, Union, Any

# ==========================================
# Завдання 1. Логування викликів (Decorator)
# Опис: Декоратор, який друкує ім'я функції, її аргументи та результат виконання.
# ==========================================
def log_calls(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        # Форматуємо аргументи для виводу
        args_str = ", ".join([str(a) for a in args])
        kwargs_str = ", ".join([f"{k}={v}" for k, v in kwargs.items()])
        all_args = ", ".join(filter(None, [args_str, kwargs_str]))
        
        print(f"-> Calling {func.__name__}({all_args})")
        result = func(*args, **kwargs)
        print(f"<- {func.__name__} returned {result}")
        return result
    return wrapper

@log_calls
def add(a: int, b: int) -> int:
    return a + b

# ==========================================
# Завдання 2. Вимірювання часу виконання (Decorator)
# Опис: Декоратор, який вимірює час виконання функції у мілісекундах.
# ==========================================
def timeit(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        duration_ms = (end_time - start_time) * 1000
        print(f"{func.__name__} took ~{duration_ms:.2f} ms")
        return result
    return wrapper

@timeit
def slow_function(n: int) -> int:
    time.sleep(0.05) # Пауза 50 мс
    return n * n

# ==========================================
# Завдання 3. Перевірка «сильного» пароля (any/all)
# Опис: Валідатор: довжина >= 8, велика літера, мала літера, цифра, спецсимвол.
# ==========================================
def is_strong_password(s: str) -> bool:
    # Визначаємо спецсимволи (пунктуацію)
    special_chars = string.punctuation
    
    conditions = [
        len(s) >= 8,                        # Довжина
        any(c.isupper() for c in s),        # Велика літера
        any(c.islower() for c in s),        # Мала літера
        any(c.isdigit() for c in s),        # Цифра
        any(c in special_chars for c in s)  # Спецсимвол
    ]
    return all(conditions)

# ==========================================
# Завдання 4. Чи всі значення «приблизно рівні»? (all)
# Опис: Перевірити, що всі елементи відрізняються від першого не більше ніж на tol.
# ==========================================
def all_close(xs: Iterable[float], tol: float = 1e-6) -> bool:
    iterator = iter(xs)
    try:
        first = next(iterator) # Беремо перший елемент
    except StopIteration:
        return True # Порожній список вважаємо валідним
        
    return all(abs(x - first) <= tol for x in iterator)

# ==========================================
# Завдання 5. Є хоч одне просте число? (any + lambda)
# Опис: Перевірити наявність принаймні одного простого числа.
# ==========================================
def is_prime(n: int) -> bool:
    if n < 2: return False
    # Перевірка дільників від 2 до квадратного кореня з n
    return all(n % i != 0 for i in range(2, int(n**0.5) + 1))

def has_prime(nums: Iterable[int]) -> bool:
    return any(is_prime(x) for x in nums)

# ==========================================
# Завдання 6. Масштабування і зсув (map + lambda)
# Опис: Для кожного елемента x обчислити scale * x + shift.
# ==========================================
def scale_and_shift(xs: Iterable[float], scale: float, shift: float) -> List[float]:
    return list(map(lambda x: scale * x + shift, xs))

# ==========================================
# Завдання 7. Фільтрація e-mail (filter + lambda)
# Опис: Залишити рядки, що містять '@' і крапку після '@'.
# ==========================================
def filter_emails(items: Iterable[str]) -> List[str]:
    # Логіка: розбити по '@', перевірити, що частин 2, і в другій є крапка
    is_valid = lambda s: '@' in s and '.' in s.split('@')[-1]
    return list(filter(is_valid, items))

# ==========================================
# Завдання 8. Частотний словник символів (reduce + lambda)
# Опис: Побудувати словник char -> count для рядка, використовуючи reduce.
# ==========================================
def char_hist(s: str) -> Dict[str, int]:
    # acc - акумулятор (словник), char - поточний символ
    # Ми створюємо новий словник (або оновлюємо), додаючи 1 до лічильника поточного символу
    reducer = lambda acc, char: {**acc, char: acc.get(char, 0) + 1}
    return reduce(reducer, s, {})

# ==========================================
# Завдання 9. Топ-K студентів за балом (lambda як key)
# Опис: Сортування: score (спадання), name (зростання). Повернути топ-K імен.
# ==========================================
def top_k(students: List[Dict[str, Union[int, str]]], k: int) -> List[str]:
    # Сортуємо: -x['score'] для спадання, x['name'] для зростання
    sorted_students = sorted(students, key=lambda x: (-x['score'], x['name']))
    # Беремо перші k елементів і витягуємо імена через map
    return list(map(lambda s: s['name'], sorted_students[:k]))

# ==========================================
# Завдання 10. Нормалізація даних (map + lambda)
# Опис: Мін-макс нормалізація до [0,1]. Формула: (x - min) / (max - min).
# ==========================================
def minmax_scale(xs: List[float]) -> List[float]:
    if not xs: return []
    min_val = min(xs)
    max_val = max(xs)
    
    if min_val == max_val:
        # Якщо всі значення однакові, уникаємо ділення на нуль
        return [0.0 for _ in xs]
    
    return list(map(lambda x: (x - min_val) / (max_val - min_val), xs))


# ==========================================
# Головна функція для перевірки всіх завдань
# ==========================================
if __name__ == "__main__":
    print("--- Task 1: Log Calls ---")
    add(2, 3)

    print("\n--- Task 2: Timeit ---")
    print(f"Result: {slow_function(10)}")

    print("\n--- Task 3: Strong Password ---")
    print(f"Qwerty12!: {is_strong_password('Qwerty12!')}")   # True
    print(f"qwerty12:  {is_strong_password('qwerty12')}")    # False (no uppercase, no symbol)
    print(f"Qwerty12:  {is_strong_password('Qwerty12')}")    # False (no symbol)

    print("\n--- Task 4: All Close ---")
    print(f"Close: {all_close([1.0, 1.0000005, 0.9999999], tol=1e-5)}") # True
    print(f"Far:   {all_close([1.0, 1.1], tol=1e-3)}")                  # False

    print("\n--- Task 5: Has Prime ---")
    print(f"[4, 6, 8, 9]:     {has_prime([4, 6, 8, 9])}")     # False
    print(f"[4, 6, 7, 9, 10]: {has_prime([4, 6, 7, 9, 10])}") # True (7 is prime)

    print("\n--- Task 6: Scale and Shift ---")
    print(scale_and_shift([1, 2, 3], 2.0, -1.0)) # [1.0, 3.0, 5.0]

    print("\n--- Task 7: Filter Emails ---")
    emails = ["a@b.com", "wrong@", "x@y", "john.doe@mail.org", "no_at_sign.com"]
    print(filter_emails(emails)) # ['a@b.com', 'john.doe@mail.org']

    print("\n--- Task 8: Char Histogram ---")
    print(char_hist("aba c")) # {'a': 2, 'b': 1, ' ': 1, 'c': 1}

    print("\n--- Task 9: Top K Students ---")
    students = [
        {"name": "Ann", "score": 90},
        {"name": "Bob", "score": 95},
        {"name": "Ada", "score": 95},
        {"name": "Zack", "score": 80}
    ]
    # Expected: ['Ada', 'Bob'] (Both 95, Ada comes before Bob alphabetically)
    print(top_k(students, 2))

    print("\n--- Task 10: MinMax Scale ---")
    print(minmax_scale([10, 20, 30])) # [0.0, 0.5, 1.0]
    print(minmax_scale([5, 5, 5]))    # [0.0, 0.0, 0.0]