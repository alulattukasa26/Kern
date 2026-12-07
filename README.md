# Kern (Python Prototype `v0.1` — `v0.9`)

## ENG

# AUTHORS:
Created from scratch by [alulattukasa26](github.com/alulattukasa26)

### TOTAL LINES: ~1850

> ⚠️ **Archive / Prototype Notice:**  
> This repository contains the **initial Python prototype** of the **Kern** programming language (`v0.1` – `v0.9`).  
> It is feature-complete for prototyping and still fully usable, but active development has moved to the native **C core (`v1.0+`)** in the main repository: **[alulattukasa26/Kern](https://github.com/alulattukasa26/Kern)**.

> MANDATORY WARNING: THE CURRENT PYTHON PROTOTYPE IS NO LONGER SUPPORTED, THERE MAY BE ERRORS AND BUGS, PLEASE UNDERSTAND

**Kern** is a minimalistic, strictly typed, and expressive programming language designed as a fast algorithmic sandbox for competitive programming, data structures, and quick hypothesis testing.

---

## ✨ Key Features (`v0.1` – `v0.9`)

* **Hybrid Typing (`make` & `var`) + Constants (`const`)**: Explicit static type enforcement (`make int x = 10`) alongside type-inferred variables (`var x = 10`) and immutable constants (`make const int MAX_N = 100`).
* **Built-in Algorithm Benchmarking (`algo` & `check`)**: Native blocks for measuring execution time (`ms`), operation complexity (`Ops`), and inline contract assertions (`check`).
* **Custom Module System (`from ... take ...`)**: Clean, expressive imports between `.krn` files (`from scripts.krn take factorial, quick_sort` or `take *`).
* **First-Class Arrays & Slices**: Typed arrays (`array[int]`), negative indexing (`arr[-1]`), Python-style slicing (`arr[1:4]`), in-place methods (`.sort()`, `.reverse()`), and `swap(a, b)`.
* **Competitive Programming Standard Library**: Built-in `min`, `max`, `len`, `set`, `sort`, `reverse`, `ord`, `chr`, `read_file`, `write_file`, and `append_file`.
* **System-Wide CLI**: Run `.krn` scripts from any directory via `kern script.krn`.

---

## 🛠 Installation & Running Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/alulattukasa26/Kern-Prototype
   cd Kern-Prototype
   ```

2. **Install the CLI in editable mode:**
   ```bash
   pip install -e .
   ```

3. **Run any `.krn` file from anywhere on your system:**
   ```bash
   kern test.krn
   ```
   *(Or run directly without installation from the project root: `py main.py test.krn`)*

---

## 📖 Language Tour & Examples

### 1. Variables, Types & Constants
```text
make int a = 42
var b = 10                  // Type inferred as int
make const int LIMIT = 1000 // Immutable constant
var const PI = 3.14159

swap(a, b)                  // Built-in value swap
a += 5
```

### 2. Functions & Recursion
```text
fn factorial(int n) -> int {
    if [n <= 1] {
        return 1
    }
    return n * factorial(n - 1)
}
```

### 3. Module System (`from ... take ...`)
**`math_utils.krn`:**
```text
fn gcd(int a, int b) -> int {
    while [b != 0] {
        var temp = b
        b = a % b
        a = temp
    }
    return a
}
```

**`main.krn`:**
```text
from math_utils.krn take gcd
// Or import everything: from math_utils.krn take *

output gcd(48, 18) // 6
```

### 4. Algorithm Benchmarking & Assertions (`algo` & `check`)
```text
from scripts.krn take factorial

algo "Factorial 10 Benchmark" {
    make int res = factorial(10)
    check res == 3628800
    output res
}
// Output:
// 3628800
// [algo: Factorial 10 Benchmark] Time: 0.211 ms | Ops: 10 | Checks: 1 passed
```

### 5. Arrays, Slices & Built-in Utilities
```text
make array[int] nums = [5, 2, 5, 1, 9, 2]

output set(nums)            // [5, 2, 1, 9]
output sort(nums)           // [1, 2, 2, 5, 5, 9]
output reverse(nums)        // [2, 9, 1, 5, 2, 5]
output nums[1:4]            // [2, 5, 1]

nums.sort()                 // In-place sort
output nums[-1]             // 9

output ord("A")             // 65
output chr(66)              // B
```

### 6. Formatted Output & File I/O
```text
output("Loading", end="... ", flush=true)
output("Done!\n")

write_file("result.txt", "Answer: 42\n")
append_file("result.txt", "Status: OK")
make str content = read_file("result.txt")
output content
```

---

## 🧰 Built-in Functions Reference

| Function / Keyword | Description | Example |
| :--- | :--- | :--- |
| `output(...)` | Prints values with optional `end` and `flush` | `output("Hi", end=" ", flush=true)` |
| `input(...)` | Reads a line from standard input | `var name = input("Name: ")` |
| `int()`, `float()`, `str()` | Explicit type casting | `var n = int("123")` |
| `len(x)` | Returns length of an array or string | `len([1, 2, 3])` |
| `min(...)`, `max(...)` | Minimum / maximum of arguments or array | `max(10, 25, 7)` |
| `set(arr)` | Removes duplicates while preserving order | `set([1, 2, 2, 3])` |
| `sort(arr)` / `.sort()` | Returns sorted copy / sorts array in-place | `arr.sort()` |
| `reverse(arr)` / `.reverse()` | Returns reversed copy / reverses in-place | `reverse("kern")` |
| `ord(ch)` / `chr(code)` | ASCII/Unicode code conversion | `ord("A")`, `chr(65)` |
| `swap(a, b)` | Swaps values of two variables or array elements | `swap(arr[0], arr[1])` |
| `read_file(path)` | Reads entire UTF-8 text file into a `str` | `read_file("in.txt")` |
| `write_file(path, text)` | Writes text to a file (overwrites) | `write_file("out.txt", "42")` |
| `append_file(path, text)` | Appends text to the end of a file | `append_file("log.txt", "ok\n")` |

---

## ⚠️ Known Prototype Limitations (Python Core)

* **Division & Array Indexing:** Because this prototype is implemented in Python, the `/` operator always returns a `float` (e.g., `10 / 2 -> 5.0`), which cannot be used directly as an array index (`arr[mid]`). As a workaround in the prototype, cast the index explicitly using `int()` (e.g., `arr[int(mid)]`). In **Kern v1.0 (C Core)**, integer division `int / int` natively yields an `int`.

---

## 🗺 Roadmap

* [x] **v0.1 – v0.4:** Lexer, Recursive Descent Parser, AST, Tree-Walk Interpreter, Control Flow, Functions
* [x] **v0.5:** Typed arrays (`array[T]`), slicing, negative indices, string/array methods
* [x] **v0.6:** Escape sequences, `output(end, flush)`, `set()`, `sort()`, `reverse()`, `ord()`, `chr()`
* [x] **v0.7:** Native `.krn` execution, system CLI (`kern`), File I/O (`read_file`, `write_file`, `append_file`)
* [x] **v0.8:** Custom module system (`from ... take ...`)
* [x] **v0.9:** Immutable constants (`const`) & algorithm benchmarking (`algo` + `check`)
* [ ] **v1.0 (Next):** Full rewrite of the core runtime and compiler/VM in **C** (`alulattukasa26/Kern`)

---

## 📄 License

Distributed under the terms specified in the `LICENCE` file.

## RUS

### АВТОРСТВО ПРИНАДЛЕЖИТ [alulattukasa26](github.com/alulattukasa26)

### ВСЕГО СТРОК ~1850

# Kern (прототип на Python `v0.1` — `v0.9`)

> ⚠️ **Уведомление об архиве/прототипе:**
> Этот репозиторий содержит **первоначальный прототип на Python** языка программирования **Kern** (`v0.1` – `v0.9`).

> Он полностью функционален для прототипирования и по-прежнему полностью пригоден для использования, но активная разработка перенесена на нативное **ядро на C (`v1.0+`)** в основном репозитории: **[alulattukasa26/Kern](https://github.com/alulattukasa26/Kern)**.

**Kern** — это минималистичный, строго типизированный и выразительный язык программирования, разработанный как быстрая алгоритмическая песочница для соревновательного программирования, структур данных и быстрой проверки гипотез.


---

## ✨ Ключевые особенности (`v0.1` – `v0.9`)

* **Гибридная типизация (`make` и `var`) + Константы (`const`)**: Явное статическое обеспечение типов (`make int x = 10`) наряду с переменными, определяемыми автоматически (`var x = 10`), и неизменяемыми константами (`make const int MAX_N = 100`).

* **Встроенное тестирование алгоритмов (`algo` и `check`)**: Нативные блоки для измерения времени выполнения (`ms`), сложности операций (`Ops`) и встроенных утверждений контрактов (`check`).

* **Пользовательская модульная система (`from ... take ...`)**: Чистый, выразительный импорт между файлами `.krn` (`from scripts.krn take factorial, quick_sort` или `take *`).

* * **Первоклассные массивы и срезы**: типизированные массивы (`array[int]`), отрицательная индексация (`arr[-1]`), срезы в стиле Python (`arr[1:4]`), методы сортировки на месте (`.sort()`, `.reverse()`) и `swap(a, b)`.

* **Стандартная библиотека для соревновательного программирования**: встроенные функции `min`, `max`, `len`, `set`, `sort`, `reverse`, `ord`, `chr`, `read_file`, `write_file` и `append_file`.

* **Системный интерфейс командной строки**: запуск скриптов `.krn` из любой директории с помощью `kern script.krn`.

---

## 🛠 Установка и локальный запуск

1. **Клонируйте репозиторий:**

``bash
git clone https://github.com/alulattukasa26/Kern-Prototype
cd Kern-Prototype
```

2. **Установите CLI в режиме редактирования:**

```bash
pip install -e .

```

3. **Запустите любой файл `.krn` из любого места в вашей системе:**

```bash

kern test.krn

```
*(Или запустите напрямую без установки из корневой директории проекта: `py main.py test.krn`)*

---

## 📖 Обзор языка и примеры

### 1. Переменные, типы и константы
```text
make int a = 42
var b = 10 // Тип определяется как int
make const int LIMIT = 1000 // Неизменяемая константа
var const PI = 3.14159

swap(a, b) // Встроенная операция обмена значениями
a += 5
```

### 2. Функции и рекурсия
```text
fn factorial(int n) -> int {
if [n <= 1] {

return 1

}

return n * факториал(n - 1)
}
```

### 3. Модульная система (`из ... взять ...`)
**`math_utils.krn`:**
```text
fn gcd(int a, int b) -> int {
    while [b != 0] {
        var temp = b
        b = a % b
        a = temp
    }
    return a
}
```

**`main.krn`:**
```text
from math_utils.krn take gcd
// Или импортировать все: from math_utils.krn take *

output gcd(48, 18) // 6
```

### 4. Бенчмаркинг алгоритмов и утверждения (`algo` и `check`)
```text
from scripts.krn take factorial

algo "Factorial 10 Benchmark" {
make int res = factorial(10)
check res == 3628800
output res
}
// Вывод:
// 3628800
// [algo: Factorial 10 Benchmark] Time: 0.211 мс | Ops: 10 | checks: 1 пройдена
```

### 5. Массивы, срезы и встроенные утилиты
```text
make array[int] nums = [5, 2, 5, 1, 9, 2]

output set(nums)            // [5, 2, 1, 9]
output sort(nums)           // [1, 2, 2, 5, 5, 9]
output reverse(nums)        // [2, 9, 1, 5, 2, 5]
output nums[1:4]            // [2, 5, 1]

nums.sort()                 // внутренная функция sort
output nums[-1]             // 9

output ord("A")             // 65
output chr(66)              // B
```

### 6. Форматированный вывод и файл Ввод/вывод
```text
output("Loading", end="... ", flush=true)
output("Done!\n")

write_file("result.txt", "Answer: 42\n")
append_file("result.txt", "Status: OK")
make str content = read_file("result.txt")
output content
```

---

## 🧰 Справочник встроенных функций

| Функция / Ключевое слово | Описание | Пример |

| :--- | :--- | :--- |

| `output(...)` | Выводит значения с необязательными `end` и `flush` | `output("Привет", end=" ", flush=true)` |

| `input(...)` | Считывает строку из стандартного ввода | `var name = input("Имя: ")` |

| `int()`, `float()`, `str()` | Явное приведение типов | `var n = int("123")` |

| `len(x)` | Возвращает длину массива или строки | `len([1, 2, 3])` |

| `min(...)`, `max(...)` | Минимум/максимум аргументов или массива | `max(10, 25, 7)` |

| `set(arr)` | Удаляет дубликаты, сохраняя порядок | `set([1, 2, 2, 3])` |

| `sort(arr)` / `.sort()` | Возвращает отсортированную копию / сортирует массив на месте | `arr.sort()` |

| `reverse(arr)` / `.reverse()` | Возвращает обратную копию / обратную сортировку на месте | `reverse("kern")` |

| `ord(ch)` / `chr(code)` | Преобразование кода ASCII/Unicode | `ord("A")`, `chr(65)` |

| `swap(a, b)` | Меняет местами значения двух переменных или элементов массива | `swap(arr[0], arr[1])` |

| `read_file(path)` | Считывает весь текстовый файл UTF-8 в строку | `read_file("in.txt")` |

| `write_file(path, text)` | Записывает текст в файл (перезаписывает) | `write_file("out.txt", "42")` |

| `append_file(path)` | Добавляет текст в файл | `append_file("script.krn", "make int num = 32")` |

---

## ⚠️ Известные ограничения прототипа (ядро Python)

* **Деление и индексация массивов:** Поскольку этот прототип реализован на Python, оператор `/` всегда возвращает `float` (например, `10 / 2 -> 5.0`), который нельзя использовать напрямую в качестве индекса массива (`arr[mid]`). В качестве обходного пути в прототипе используйте явное преобразование индекса с помощью `int()` (например, `arr[int(mid)]`). В **Kern v1.0 (ядро C)** целочисленное деление `int / int` изначально возвращает `int`.


---

## 🗺 План развития

* [x] **v0.1 – v0.4:** Лексер, рекурсивный нисходящий парсер, AST, интерпретатор обхода дерева, управление потоком выполнения, функции
* [x] **v0.5:** Типизированные массивы (`array[T]`), срезы, отрицательные индексы, методы строк/массивов
* [x] **v0.6:** Экранирующие последовательности, `output(end, flush)`, `set()`, `sort()`, `reverse()`, `ord()`, `chr()`
* [x] **v0.7:** Нативный запуск `.krn`, системный интерфейс командной строки (`kern`), файловый ввод-вывод (`read_file`, `write_file`, `append_file`)
* [x] **v0.8:** Пользовательская модульная система (`from ... take ...`)
* [x] **v0.9:** Неизменяемые константы (`const`) и тестирование алгоритмов (`algo` + `check`)
* [ ] **v1.0 (Следующая версия):** Полная переработка ядра среды выполнения и компилятора/виртуальной машины на **C** (`alulattukasa26/Kern`)

---

## 📄 Лицензия

Распространяется на условиях, указанных в файле `LICENCE`.