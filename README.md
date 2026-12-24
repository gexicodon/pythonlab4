# Лабораторная работа №4 по Python
Реализация алгоритма (итеративно и рекурсивно) ,двух сортировок , абстрактного типа данных, генерации данных и бенчмарка сортировок с сохранением отчёта в `.csv` формате.

# Установка проекта

Клонируйте репозиторий: 
```bash
git clone https://github.com/gexicodon/pythonlab4.git 
cd pythonlab4
```
Установите проект:
```bash
python -m pip install -e .
```

# Использование проекта
Импортируйте необходимые алгоритмы и генераторы данных из пакета algorithms.

Пример использования алгоритма Евклида 
```python
from algorithms.greatest_common_divisor import gcd_recursive, gcd_iterative

print(gcd_recursive(48, 18)) # 6
print(gcd_iterative(48, 18)) # 6
```
Пример использования heap и selection сортировок
```python
from algorithms.sorts import heapsort, selection_sort

print(heapsort([5, 4, 1, 2])) # [1, 2, 4, 5]
print(selection_sort([5, 4, 1, 2])) # [1, 2, 4, 5]
```

Пример использование priority queue
```python
from algorithms.adt import PriorityQueue

pq = PriorityQueue() 
pq.push(("sleep", 1)) # принимает кортеж из двух элементов, нулевой элемент которого - значение, а певрый - приоритет
pq.peek() # возвращает элемент без удаления из очереди, первый на выход с учётом приоритета и порядка добавления в очередь
pq.pop() # удаляет элемент, первый на выход с учётом приоритета и порядка добавления в очередь
```
Пример генерации данных
```python
from algorithms.generate_data import generate_random, generate_sorted

data = generate_random(size=100, seed=67)
sorted_data = generate_sorted(size=100, seed=68)
```

Запуск бенчмарка: из корня проекта выполните

```bash
python -m algorithms 
```

Запуск тестов
```bash
pytest
```
Проверка качества кода
```bash
ruff check .
```
# Нахождение НОД двух чисел
Для реализации нахождения НОД двух чисел использовался алгоритм Евклида

## Сравнение рекурсивного и итерационного методов
| Характеристика | Рекурсивно | Итеративно |
| :---: | :---: | :---: |
| Время | $O(\log(\min(a,b)))$ | $O(\log(\min(a,b)))$|
| Память | $O(\log(\min(a,b)))$ | $O(1)$ |

Использование:
```python
from algorithms.greatest_common_divisor import gcd_recursive, gcd_iterative

print(gcd_recursive(48, 18)) # 6
print(gcd_iterative(48, 18)) # 6
```
# Heap и Selection сортировки

| Характеристика | Heap Sort | Selection Sort |
| :---: | :---: | :---: |
| Время | $O(n \log n)$ | $O(n^2)$ |
| Память | $O(1)$ | $O(1)$ |
Использование:
```python
from algorithms.sorts import heapsort, selection_sort

print(heapsort([5, 4, 1, 2])) # [1, 2, 4, 5]
print(selection_sort([5, 4, 1, 2])) # [1, 2, 4, 5]
```

# Priority Queue

| Операция | Время | Память |
| :---: | :---: | :---: |
| `push` | $O(\log n)$ | $O(1)$ |
| `pop` | $O(\log n)$ | $O(1)$ |
| `peek` | $O(1)$ | $O(1)$ |
| `len` | $O(1)$ | $O(1)$ |
| `bool` | $O(1)$ | $O(1)$ |
Использование:
```python
from algorithms.adt import PriorityQueue

pq = PriorityQueue() 
pq.push(("sleep", 1)) # принимает кортеж из двух элементов, нулевой элемент которого - значение, а певрый - приоритет
pq.peek() # возвращает элемент без удаления из очереди, первый на выход с учётом приоритета и порядка добавления в очередь
pq.pop() # удаляет элемент, первый на выход с учётом приоритета и порядка добавления в очередь
print(len(pq)) # выводит количество элементов в очереди
print(bool(pq)) # False - если элементов в очереди нет, иначе True
```
# Генерация данных
Использование:
```python
from algorithms.generate_data import generate_random, generate_sorted, generate_with_duplicates, generate_almost_sorted, generate_reversed_sorted

data = generate_random(size=100, seed=67) # рандомный
sorted_data = generate_sorted(size=100, seed=68) # сортированный
data_with_duplicates = generate_with_duplicates(size=100, seed=6675) # с дубликатами
data_almost_sorted = generate_almost_sorted(size=100, seed=43278) # почти отсортированный
data_reversed_sorted = generate_reversed_sorted(size=100, seed=421) # сортированный в обратном порядке
```

# Бенчмарк
В корне проекта:
```bash
python -m algorithms
```
По желанию можно ввести название файла (иначе названием послужит seed), и ваш сид (иначе он выберется рандомно).

Результаты сохраняются в папке benchmark_results в CSV такого формата:

| algorithm | generator | size | seed | time |
| :---: | :---: | :---: | :---: | :---: |

# Структура проекта
```text
benchmark_results/              # .csv отчёты бенчмарка
src/
  algorithms/
    adt.py                      # абстрактный тип данных priority queue
    benchmark.py                # бенчмарк
    errors.py                   # ошибки
    __main__.py                 # точка входа в приложение
    generate_data.py            # генерация данных
    greatest_common_divisor.py  # НОД двух чисел
    sorts.py                    # selection и heap сортировки
tests/
    test_adt.py
    test_gcd.py
    test_generate_data.py
    test_sorts.py
```
