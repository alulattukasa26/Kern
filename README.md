# ⚙️ Kern Programming Language

### ENG:
**Kern** is a minimalistic, strict, and expressive programming language designed specifically for writing algorithms, data structures, and competitive programming solutions.

> 🚀 **Project Status:** Active Development (`v0.8`). The current prototype is implemented in Python as a tree-walk interpreter with lexical scoping, functions, and recursion. Next major milestone: rewriting the core in **C** for maximum execution speed.

---

## ✨ Key Features

* **Hybrid Typing (`var` & `make`):** Use fast type inference with `var` for local loop counters, or enforce strict type safety with `make` (`make int x = 10`, `make array[int] arr = ...`).
* **Built-in Algorithmic Primitives:** Native in-place `swap(a, b)` operation (works with both variables and array elements like `swap(arr[i], arr[j])`), alongside fast built-in `min()` and `max()`.
* **Functions & Recursion:** First-class support for typed and untyped functions (`fn`), `return`, lexical environments (`Environment`), and recursion.
* **Clean C-Style Syntax:** Expressive constructs without unnecessary visual clutter (`for [var i = 0, i < n, i = i + 1]`, `if [x > 0]`).
* **Clear Error Reporting:** Dedicated exception hierarchy (`KernSyntaxError`, `KernTypeError`, `KernNameError`, `KernRuntimeError`) with exact line and column tracking.

---

## 🚀 Code Examples

### Recursive Factorial (`from v0.3`):
```text
fn fact(int n) -> int {
    if [n <= 1] {
        return 1
    }
    return n * fact(n - 1)
}

output fact(5) // 120
```

### In-Place Bubble Sort (`from v0.3`):
```text
make array[int] arr = [64, 34, 25, 12, 22, 11, 90]
make int n = 7

for [var i = 0, i < n - 1, i = i + 1] {
    for [var j = 0, j < n - i - 1, j = j + 1] {
        if [arr[j] > arr[j + 1]] {
            swap(arr[j], arr[j + 1])
        }
    }
}

output arr // [11, 12, 22, 25, 34, 64, 90]
```

---

Example of a separate file, test.krn (Use `py main.py test.krn` in the console.):
```text
write_file("output.txt", "Hello from Kern v0.7!\n")
append_file("output.txt", "Line 2: File I/O works!")

make str data = read_file("output.txt")
output data
```


## 🛠 Running Locally

1. Clone the repository:
```bash
git clone https://github.com/Kern
cd kern
```

## 🗺 Roadmap

- [x] **v0.1:** Lexer, AST, recursive descent parser, basic interpreter, and arithmetic operations.
- [x] **v0.2:** Strict arrays (`array[type]`), indexing, variable reassignment, `swap`, `min`/`max`, comparisons, logical operators, `if/else`, and `while`/`for` loops.
- [x] **v0.3:** Lexical scoping (`Environment`), user-defined functions (`fn`), `return`, and recursion.
- [x] **v0.4:** Array slicing (`arr[1:4]`), built-in `len(arr)`, and compound assignments (`+=`, `-=`).
- [x] **v0.5:** Core algorithmic & math built-ins: `sum()`, `pow()`, `bin()`, `enumerate()`, `zip()`, type casting (`int()`, `float()`, `str()`), and `.isdigit()`.
- [x] **v0.6:** Data structure & sequence utilities: `set`, `ord()` / `chr()`, `sort()`, and `reverse()`.
- [x] **v0.7:** Native `.krn` source files, CLI runner (`kern main.krn`), and file I/O operations.
- [x] **v0.8:** Module system — importing functions and algorithms across multiple `.krn` files.
- [ ] **v0.9:** Dedicated `algo` construct (built-in step/swap counters, execution profiling, and memoization) + architecture prep for C.
- [ ] **v1.0:** Rewriting the interpreter/compiler core in **C**.

---

## 👤 Author

Built from scratch by [@alulattukasa26](https://github.com/alulattukasa26/) as an open engineering project.



### RUS:

**Kern** — это минималистичный, строгий и выразительный язык программирования, разработанный специально для написания алгоритмов, структур данных и решений для соревновательных программ.

> 🚀 **Статус проекта:** Активная разработка (`v0.8`). Текущий прототип реализован на Python как интерпретатор обхода дерева с лексической областью видимости, функциями и рекурсией. Следующий важный этап: переписывание ядра на **C** для максимальной скорости выполнения.

---

## ✨ Ключевые особенности

* **Гибридная типизация (`var` и `make`):** Используйте быстрый вывод типов с `var` для локальных счетчиков циклов или обеспечьте строгую типобезопасность с помощью `make` (`make int x = 10`, `make array[int] arr = ...`).

* **Встроенные алгоритмические примитивы:** Нативная операция `swap(a, b)` (работает как с переменными, так и с элементами массива, например, `swap(arr[i], arr[j])`), а также быстрые встроенные функции `min()` и `max()`.

* **Функции и рекурсия:** Первоклассная поддержка типизированных и нетипизированных функций (`fn`), `return`, лексических окружений (`Environment`) и рекурсии.

* **Чистый синтаксис в стиле C:** Выразительные конструкции без лишнего визуального беспорядка (`for [var i = 0, i < n, i = i + 1]`, `if [x > 0]`).

* **Четкая отчетность об ошибках:** Специализированная иерархия исключений (`KernSyntaxError`, `KernTypeError`, `KernNameError`, `KernRuntimeError`) с точным отслеживанием строк и столбцов.


---

## 🚀 Примеры кода

### Рекурсивный факториал (`из v0.3`):
```text
fn fact(int n) -> int {
if [n <= 1] {
return 1

}
return n * fact(n - 1)
}

output fact(5) // 120
```

### Сортировка пузырьком на месте (`из v0.3`):
```text
make array[int] arr = [64, 34, 25, 12, 22, 11, 90]
make int n = 7

for [var i = 0, i < n - 1, i = i + 1] {

for [var j = 0, j < n - i - 1, j = j + 1] {
if [arr[j] > arr[j + 1]] {

    swap(arr[j], arr[j + 1])
}
}
}


output arr // [11, 12, 22, 25, 34, 64, 90]
```

---

Пример отдельного файла test.krn (Используйте `py main.py test.krn` в консоли):
```text
write_file("output.txt", "Hello from Kern v0.7!\n")
append_file("output.txt", "Line 2: File I/O works!")

make str data = read_file("output.txt")
output data
```

## 🛠 Запуск локально

1. Клонируйте репозиторий:
```bash
git clone https://github.com/Kern
cd kern
```

## 🗺 План развития

- [x] **v0.1:** Лексер, AST, рекурсивный нисходящий парсер, базовый интерпретатор и арифметические операции.

- [x] **v0.2:** Строгие массивы (`array[type]`), индексация, переназначение переменных, `swap`, `min`/`max`, сравнения, логические операторы, `if/else` и циклы `while`/`for`.

- [x] **v0.3:** Лексическая область видимости (`Environment`), определяемые пользователем функции (`fn`), `return` и рекурсия.

- [x] **v0.4:** Срезы массивов (`arr[1:4]`), встроенная функция `len(arr)` и составные присваивания (`+=`, `-=`).

- [x] **v0.5:** Основные встроенные функции алгоритмов и математических вычислений: `sum()`, `pow()`, `bin()`, `enumerate()`, `zip()`, приведение типов (`int()`, `float()`, `str()`) и `.isdigit()`.

- [x] **v0.6:** Утилиты для работы со структурами данных и последовательностями: `set`, `ord()` / `chr()`, `sort()` и `reverse()`.

- [x] **v0.7:** Нативные исходные файлы `.krn`, запуск через командную строку (`kern main.krn`) и операции ввода-вывода файлов.

- [x] **v0.8:** Модульная система — импорт функций и алгоритмов из нескольких файлов `.krn`.

- [ ] **v0.9:** Специализированная конструкция `algo` (встроенные счетчики шагов/замен, профилирование выполнения и мемоизация) + подготовка архитектуры для C.

- [ ] **v1.0:** Переписывание ядра интерпретатора/компилятора на **C**.

---

## 👤 Автор

Создано с нуля [@alulattukasa26](https://github.com/alulattukasa26) как проект с открытым исходным кодом.