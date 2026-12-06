# ⚙️ Kern Programming Language

**Kern** is a minimalistic, strict, and expressive programming language designed specifically for writing algorithms, data structures, and competitive programming solutions.

> 🚀 **Project Status:** Active Development (`v0.3`). The current prototype is implemented in Python as a tree-walk interpreter with lexical scoping, functions, and recursion. Next major milestone: rewriting the core in **C** for maximum execution speed.

---

## ✨ Key Features

* **Hybrid Typing (`var` & `make`):** Use fast type inference with `var` for local loop counters, or enforce strict type safety with `make` (`make int x = 10`, `make array[int] arr = ...`).
* **Built-in Algorithmic Primitives:** Native in-place `swap(a, b)` operation (works with both variables and array elements like `swap(arr[i], arr[j])`), alongside fast built-in `min()` and `max()`.
* **Functions & Recursion:** First-class support for typed and untyped functions (`fn`), `return`, lexical environments (`Environment`), and recursion.
* **Clean C-Style Syntax:** Expressive constructs without unnecessary visual clutter (`for [var i = 0, i < n, i = i + 1]`, `if [x > 0]`).
* **Clear Error Reporting:** Dedicated exception hierarchy (`KernSyntaxError`, `KernTypeError`, `KernNameError`, `KernRuntimeError`) with exact line and column tracking.

---

## 🚀 Code Examples

### Recursive Factorial (`v0.3`):
```text
fn fact(int n) -> int {
    if [n <= 1] {
        return 1
    }
    return n * fact(n - 1)
}

output fact(5) // 120
```

### In-Place Bubble Sort (`v0.3`):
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

## 🛠 Running Locally

1. Clone the repository:
```bash
git clone https://github.com
cd kern
```

2. Run the test script (requires Python 3.10+):
```bash
python main.py
```

---

## 🗺 Roadmap

- [x] **v0.1:** Lexer, AST, recursive descent parser, basic interpreter, and arithmetic operations.
- [x] **v0.2:** Strict arrays (`array[type]`), indexing, variable reassignment, `swap`, `min`/`max`, comparisons, logical operators, `if/else`, and `while`/`for` loops.
- [x] **v0.3:** Lexical scoping (`Environment`), user-defined functions (`fn`), `return`, and recursion.
- [ ] **v0.4:** Array slicing (`arr[1:4]`), built-in `len(arr)`, and compound assignments (`+=`, `-=`).
- [ ] **v0.5:** Core algorithmic & math built-ins: `sum()`, `pow()`, `bin()`, `enumerate()`, `zip()`, type casting (`int()`, `float()`, `str()`), and `.isdigit()`.
- [ ] **v0.6:** Data structure & sequence utilities: `set`, `ord()` / `chr()`, `sort()`, and `reverse()`.
- [ ] **v0.7:** Native `.krn` source files, CLI runner (`kern main.krn`), and file I/O operations.
- [ ] **v0.8:** Module system — importing functions and algorithms across multiple `.krn` files.
- [ ] **v0.9:** Dedicated `algo` construct (built-in step/swap counters, execution profiling, and memoization) + architecture prep for C.
- [ ] **v1.0:** Rewriting the interpreter/compiler core in **C**.

---

## 👤 Author

Built from scratch by [@alulattukasa26](https://github.com) as an open engineering project.
