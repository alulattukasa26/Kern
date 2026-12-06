from typing import Any
from .errors import KernRuntimeError, KernTypeError


def _ensure_exact_args(name: str, args: list[Any], expected: int, line: int, column: int) -> None:
    if len(args) != expected:
        raise KernRuntimeError(
            f"'{name}' expects exactly {expected} argument(s), got {len(args)}",
            line,
            column,
        )


def _is_number(val: Any) -> bool:
    return isinstance(val, (int, float)) and not isinstance(val, bool)


def builtin_len(args: list[Any], line: int, column: int) -> int:
    _ensure_exact_args("len", args, 1, line, column)
    if not isinstance(args[0], (list, str)):
        raise KernTypeError(f"'len' expects array or str, got '{type(args[0]).__name__}'", line, column)
    return len(args[0])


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


def builtin_bin(args: list[Any], line: int, column: int) -> str:
    _ensure_exact_args("bin", args, 1, line, column)
    val = args[0]
    if isinstance(val, bool) or not isinstance(val, int):
        raise KernTypeError(f"'bin' expects 'int', got '{type(val).__name__}'", line, column)
    if val < 0:
        return "-" + bin(val)[3:]
    return bin(val)[2:]


def builtin_enumerate(args: list[Any], line: int, column: int) -> list[list[Any]]:
    _ensure_exact_args("enumerate", args, 1, line, column)
    if not isinstance(args[0], (list, str)):
        raise KernTypeError(f"'enumerate' expects array or str, got '{type(args[0]).__name__}'", line, column)
    return [[idx, item] for idx, item in enumerate(args[0])]


def builtin_zip(args: list[Any], line: int, column: int) -> list[list[Any]]:
    if len(args) < 2:
        raise KernRuntimeError(f"'zip' expects at least 2 arguments, got {len(args)}", line, column)
    for idx, seq in enumerate(args):
        if not isinstance(seq, (list, str)):
            raise KernTypeError(f"'zip' argument {idx + 1} must be array or str, got '{type(seq).__name__}'", line, column)
    return [list(pair) for pair in zip(*args)]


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


def builtin_str(args: list[Any], line: int, column: int) -> str:
    _ensure_exact_args("str", args, 1, line, column)
    val = args[0]
    if isinstance(val, bool):
        return "true" if val else "false"
    return str(val)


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
}
