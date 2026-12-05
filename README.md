# Kern Programming Language

**Kern** (Prototype on python) is a minimalistic, strict, and expressive programming language designed specifically for writing algorithms, data structures, and competitive programming solutions.

> **Project Status:** Active Development (`v0.2-alpha`). The current prototype is implemented in Python as a tree-walk interpreter, with plans to rewrite the core in **C** for maximum execution speed.

---

## Key Features

* **Hybrid Typing (`var` & `make`):** Use fast type inference with `var` for local loop counters, or enforce strict type safety with `make` (`make int x = 10`, `make array[int] arr = ...`).
* **Built-in Algorithmic Primitives:** Native in-place `swap(a, b)` operation (works with both variables and array elements like `swap(arr[i], arr[j])`), alongside fast built-in `min()` and `max()`.
* **Clean C-Style Syntax:** Expressive constructs without unnecessary visual clutter (`for [var i = 0, i < n, i += 1]`).
* **Clear Error Reporting:** Dedicated exception hierarchy (`KernSyntaxError`, `KernTypeError`, `KernNameError`, `KernRuntimeError`) with exact line and column tracking.

---

## Code Examples

### Working Now (`v0.2 Sprint 1`):
```text
// Strictly typed array declaration
make array[int] arr1 = [5, 5, 1, 3, 85, 22, 333]

// In-place swap of array elements
swap(arr1[0], arr1[2])

output arr1[0]    // 1
output min(arr1)  // 1
output max(arr1)  // 333
```

### Target Algorithm Syntax (`v0.2` — In Progress):
```text
// Factorial calculation
make int n = 5
make int res = 1

for [var i = 1, i <= n, i = i + 1] {
    res = res * i
}

output res // 120
```

---

## 🛠 Running Locally

1. Clone the repository:
```bash
git clone https://github.com/alulattukasa26/Kern
cd Kern
```

2. Run the test script (requires Python 3.10+):
```bash
python main.py
```

---

## 🗺 Roadmap

- [x] **v0.1:** Lexer, AST, recursive descent parser, basic interpreter, and arithmetic operations.
- [x] **v0.2 (Sprint 1):** Strict arrays (`array[type]`), indexing, variable reassignment, `swap`, and `min`/`max`.
- [ ] **v0.2 (Sprint 2):** Comparison operators (`<`, `>`, `<=`, `>=`, `==`, `!=`), logical operators (`&&`, `||`, `!`), `if/else` conditionals, and `while` / `for` loops.
- [ ] **v0.2 (Sprint 3):** User-defined functions (`fn`) and `return`.
- [ ] **v0.3:** Array slicing (`arr[1:4]`) and built-in algorithmic utilities.
- [ ] **v1.0:** Rewriting the interpreter/compiler core in **C**.

---

## 👤 Author

Built from scratch as an open engineering project. Follow the devlogs on YouTube and TikTok!
