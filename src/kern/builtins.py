### IMPORTS ###
from typing import Any
from .errors import KernRuntimeError, KernTypeError

# SOME FUNCTIONS ARE NOT EXPLAINED #

def _ensure_exact_args(name: str, args: list[Any], expected: int, line: int, column: int) -> None:
    if len(args) != expected:
        raise KernRuntimeError(
            f"'{name}' expects exactly {expected} argument(s), got {len(args)}",
            line,
            column,
        )

# Checks - is number?
def _is_number(val: Any) -> bool:
    return isinstance(val, (int, float)) and not isinstance(val, bool)

# Function len() (len(arr)) or (len("Hello"))
def builtin_len(args: list[Any], line: int, column: int) -> int:
    _ensure_exact_args("len", args, 1, line, column)
    if not isinstance(args[0], (list, str)):
        raise KernTypeError(f"'len' expects array or str, got '{type(args[0]).__name__}'", line, column)
    return len(args[0])

# Function min() (min(arr))
def builtin_min(args: list[Any], line: int, column: int) -> Any:
    if not args:
        raise KernRuntimeError("'min' expects at least 1 argument", line, column)
    items = args[0] if (len(args) == 1 and isinstance(args[0], list)) else args
    if not items:
        raise KernRuntimeError("Cannot find min of an empty array", line, column)
    try:
        return min(items)
    except TypeError:
        raise KernTypeError("Cannot compare incompatible types in 'min'", line, column)

# Function max() (max(arr))
def builtin_max(args: list[Any], line: int, column: int) -> Any:
    if not args:
        raise KernRuntimeError("'max' expects at least 1 argument", line, column)
    items = args[0] if (len(args) == 1 and isinstance(args[0], list)) else args
    if not items:
        raise KernRuntimeError("Cannot find max of an empty array", line, column)
    try:
        return max(items)
    except TypeError:
        raise KernTypeError("Cannot compare incompatible types in 'max'", line, column)

# Function sum() (sum(a, b))
def builtin_sum(args: list[Any], line: int, column: int) -> int | float:
    _ensure_exact_args("sum", args, 1, line, column)
    if not isinstance(args[0], list):
        raise KernTypeError(f"'sum' expects an array, got '{type(args[0]).__name__}'", line, column)
    total: int | float = 0
    for item in args[0]:
        if not _is_number(item):
            raise KernTypeError(f"'sum' requires numeric elements, got '{type(item).__name__}'", line, column)
        total += item
    return total

# Function pow() (pow(5, 2)) - 25
def builtin_pow(args: list[Any], line: int, column: int) -> int | float:
    if len(args) not in (2, 3):
        raise KernRuntimeError(f"'pow' expects 2 or 3 arguments, got {len(args)}", line, column)
    for idx, val in enumerate(args):
        if not _is_number(val):
            raise KernTypeError(f"'pow' argument {idx + 1} must be numeric, got '{type(val).__name__}'", line, column)
    if len(args) == 3:
        if not all(isinstance(x, int) and not isinstance(x, bool) for x in args):
            raise KernTypeError("3-argument 'pow(base, exp, mod)' requires 'int' arguments", line, column)
        if args[2] == 0:
            raise KernRuntimeError("Modulo by zero in 'pow'", line, column)
        return pow(args[0], args[1], args[2])
    return pow(args[0], args[1])

# Function bin() (bin(5)) - 0b101
def builtin_bin(args: list[Any], line: int, column: int) -> str:
    _ensure_exact_args("bin", args, 1, line, column)
    val = args[0]
    if isinstance(val, bool) or not isinstance(val, int):
        raise KernTypeError(f"'bin' expects 'int', got '{type(val).__name__}'", line, column)
    if val < 0:
        return "-" + bin(val)[3:]
    return bin(val)[2:]

# Function enumerate()
def builtin_enumerate(args: list[Any], line: int, column: int) -> list[list[Any]]:
    _ensure_exact_args("enumerate", args, 1, line, column)
    if not isinstance(args[0], (list, str)):
        raise KernTypeError(f"'enumerate' expects array or str, got '{type(args[0]).__name__}'", line, column)
    return [[idx, item] for idx, item in enumerate(args[0])]

# Function zip()
def builtin_zip(args: list[Any], line: int, column: int) -> list[list[Any]]:
    if len(args) < 2:
        raise KernRuntimeError(f"'zip' expects at least 2 arguments, got {len(args)}", line, column)
    for idx, seq in enumerate(args):
        if not isinstance(seq, (list, str)):
            raise KernTypeError(f"'zip' argument {idx + 1} must be array or str, got '{type(seq).__name__}'", line, column)
    return [list(pair) for pair in zip(*args)]

# Function int() (int("32")) | (int(5.0))
def builtin_int(args: list[Any], line: int, column: int) -> int:
    _ensure_exact_args("int", args, 1, line, column)
    val = args[0]
    if isinstance(val, bool):
        return 1 if val else 0
    if isinstance(val, (int, float)):
        return int(val)
    if isinstance(val, str):
        try:
            return int(val.strip())
        except ValueError:
            raise KernRuntimeError(f"Cannot convert string '{val}' to 'int'", line, column)
    raise KernTypeError(f"Cannot convert '{type(val).__name__}' to 'int'", line, column)

# Function float() (float(5)) - 5.0
def builtin_float(args: list[Any], line: int, column: int) -> float:
    _ensure_exact_args("float", args, 1, line, column)
    val = args[0]
    if isinstance(val, bool):
        return 1.0 if val else 0.0
    if isinstance(val, (int, float)):
        return float(val)
    if isinstance(val, str):
        try:
            return float(val.strip())
        except ValueError:
            raise KernRuntimeError(f"Cannot convert string '{val}' to 'float'", line, column)
    raise KernTypeError(f"Cannot convert '{type(val).__name__}' to 'float'", line, column)

# Function str() (str(55)) - "55"
def builtin_str(args: list[Any], line: int, column: int) -> str:
    _ensure_exact_args("str", args, 1, line, column)
    val = args[0]
    if isinstance(val, bool):
        return "true" if val else "false"
    return str(val)

# Function set()
def builtin_set(args: list[Any], line: int, column: int) -> list[Any]:
    if not args:
        return []
    _ensure_exact_args("set", args, 1, line, column)
    if not isinstance(args[0], (list, str)):
        raise KernTypeError(f"'set' expects array or str, got '{type(args[0]).__name__}'", line, column)
    # Сохраняем порядок первых вхождений, убирая дубликаты
    seen: list[Any] = []
    for item in args[0]:
        if item not in seen:
            seen.append(item)
    return seen

# Function ord() (ord(f)) - 102
def builtin_ord(args: list[Any], line: int, column: int) -> int:
    _ensure_exact_args("ord", args, 1, line, column)
    if not isinstance(args[0], str) or len(args[0]) != 1:
        raise KernTypeError("'ord' expects a single character string (length 1)", line, column)
    return ord(args[0])

# Function chr() (chr(72)) - F (uppercase letter)
def builtin_chr(args: list[Any], line: int, column: int) -> str:
    _ensure_exact_args("chr", args, 1, line, column)
    if isinstance(args[0], bool) or not isinstance(args[0], int):
        raise KernTypeError(f"'chr' expects 'int', got '{type(args[0]).__name__}'", line, column)
    try:
        return chr(args[0])
    except ValueError:
        raise KernRuntimeError(f"Invalid character code {args[0]} in 'chr'", line, column)

# Function sort() (sort(arr))
def builtin_sort(args: list[Any], line: int, column: int) -> list[Any]:
    _ensure_exact_args("sort", args, 1, line, column)
    if not isinstance(args[0], list):
        raise KernTypeError(f"'sort' expects an array, got '{type(args[0]).__name__}'", line, column)
    try:
        return sorted(args[0])
    except TypeError:
        raise KernTypeError("Cannot sort array with incompatible element types", line, column)

# Function reverse()
def builtin_reverse(args: list[Any], line: int, column: int) -> list[Any] | str:
    _ensure_exact_args("reverse", args, 1, line, column)
    if not isinstance(args[0], (list, str)):
        raise KernTypeError(f"'reverse' expects array or str, got '{type(args[0]).__name__}'", line, column)
    return args[0][::-1]

## I/O OPERATIONS /##
# Function read_file()
def builtin_read_file(args: list[Any], line: int, column: int) -> str:
    _ensure_exact_args("read_file", args, 1, line, column)
    path = args[0]
    if not isinstance(path, str):
        raise KernTypeError(f"'read_file' expects file path as 'str', got '{type(path).__name__}'", line, column)
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except OSError as e:
        raise KernRuntimeError(f"Failed to read file '{path}': {e.strerror or e}", line, column)

# Function write_file()
def builtin_write_file(args: list[Any], line: int, column: int) -> bool:
    _ensure_exact_args("write_file", args, 2, line, column)
    path, content = args[0], args[1]
    if not isinstance(path, str):
        raise KernTypeError(f"'write_file' path must be 'str', got '{type(path).__name__}'", line, column)
    if not isinstance(content, str):
        raise KernTypeError(f"'write_file' content must be 'str', got '{type(content).__name__}'", line, column)
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        return True
    except OSError as e:
        raise KernRuntimeError(f"Failed to write file '{path}': {e.strerror or e}", line, column)

# Function write_file()
def builtin_append_file(args: list[Any], line: int, column: int) -> bool:
    _ensure_exact_args("append_file", args, 2, line, column)
    path, content = args[0], args[1]
    if not isinstance(path, str):
        raise KernTypeError(f"'append_file' path must be 'str', got '{type(path).__name__}'", line, column)
    if not isinstance(content, str):
        raise KernTypeError(f"'append_file' content must be 'str', got '{type(content).__name__}'", line, column)
    try:
        with open(path, "a", encoding="utf-8") as f:
            f.write(content)
        return True
    except OSError as e:
        raise KernRuntimeError(f"Failed to append to file '{path}': {e.strerror or e}", line, column)


# Main builtins dictionary
BUILTINS: dict[str, Any] = {
    "len": builtin_len,
    "min": builtin_min,
    "max": builtin_max,
    "sum": builtin_sum,
    "pow": builtin_pow,
    "bin": builtin_bin,
    "enumerate": builtin_enumerate,
    "zip": builtin_zip,
    "int": builtin_int,
    "float": builtin_float,
    "str": builtin_str,
    "set": builtin_set,
    "ord": builtin_ord,
    "chr": builtin_chr,
    "sort": builtin_sort,
    "reverse": builtin_reverse,
    "read_file": builtin_read_file,
    "write_file": builtin_write_file,
    "append_file": builtin_append_file,
}
