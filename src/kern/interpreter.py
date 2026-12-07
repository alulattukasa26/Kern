from typing import Any
from .ast_nodes import (
    Stmt,
    TypeSpec,
    VarDeclStmt,
    OutputStmt,
    LiteralNode,
    Expr,
    VarAccessNode,
    BinaryOpNode,
    ArrayLiteralNode, 
    IndexAccessNode, 
    CallExprNode, 
    AssignStmt, 
    SwapStmt,
    UnaryOpNode,
    ForStmt,
    WhileStmt,
    IfStmt,
    FnDeclStmt,
    ReturnStmt,
    SliceAccessNode,
    MethodCallNode,
    ExprStmt,
    ImportStmt,
    CheckStmt,
    AlgoStmt
)
from .errors import (
    KernRuntimeError,
    KernTypeError,
    KernNameError,
    KernSyntaxError
)
from .environment import Environment
from .tokens import TokenType
from .builtins import BUILTINS
from pathlib import Path
import time

# SOME FUNCTIONS ARE NOT EXPLAINED DUE TO THE LARGE FILE AND TIME WASTE #

class ReturnSignal(Exception):
    def __init__(self, value: Any) -> None:
        self.value = value


class Interpreter:
    def __init__(self, base_dir: Path | None = None) -> None:
        self.global_env = Environment()
        self.env = self.global_env
        self.functions: dict[str, FnDeclStmt] = {}
        self.base_dir = base_dir or Path.cwd()
        self._loaded_modules: dict[Path, Interpreter] = {}
        self.ops_count: int = 0
        self.checks_passed: int = 0

    def run(self, statements: list[Stmt]) -> None:
        for stmt in statements:
            self.execute(stmt)

    def execute(self, stmt: Stmt) -> None:
        if isinstance(stmt, VarDeclStmt):
            val = self.evaluate(stmt.value)
            if stmt.type_spec is not None:
                self._check_type(val, stmt.type_spec, stmt.line, stmt.column)
            self.env.define(stmt.name, val, stmt.type_spec, stmt.line, stmt.column, is_const=stmt.is_const)

        elif isinstance(stmt, AssignStmt):
            val = self.evaluate(stmt.value)
            self._set_location(stmt.target, val)

        elif isinstance(stmt, SwapStmt):
            if not isinstance(stmt.left, (VarAccessNode, IndexAccessNode)) or not isinstance(stmt.right, (VarAccessNode, IndexAccessNode)):
                raise KernSyntaxError("Swap arguments must be variables or array elements", stmt.line, stmt.column)
            left_val = self._get_location(stmt.left)
            right_val = self._get_location(stmt.right)
            self._set_location(stmt.left, right_val)
            self._set_location(stmt.right, left_val)

        elif isinstance(stmt, OutputStmt):
            val = self.evaluate(stmt.value)
            end_val = "\n"
            if stmt.end is not None:
                raw_end = self.evaluate(stmt.end)
                if not isinstance(raw_end, str):
                    raise KernTypeError(f"'end' in output() must be 'str', got '{type(raw_end).__name__}'", stmt.line, stmt.column)
                end_val = raw_end

            flush_val = False
            if stmt.flush is not None:
                raw_flush = self.evaluate(stmt.flush)
                if not isinstance(raw_flush, bool):
                    raise KernTypeError(f"'flush' in output() must be 'bool', got '{type(raw_flush).__name__}'", stmt.line, stmt.column)
                flush_val = raw_flush

            text = ("true" if val else "false") if isinstance(val, bool) else str(val)
            print(text, end=end_val, flush=flush_val)

        elif isinstance(stmt, IfStmt):
            cond = self.evaluate(stmt.condition)
            if not isinstance(cond, bool):
                raise KernTypeError(f"'if' condition must be 'bool', got '{type(cond).__name__}'", stmt.line, stmt.column)
            if cond:
                self._execute_block(stmt.then_block, Environment(self.env))
            elif stmt.else_block is not None:
                self._execute_block(stmt.else_block, Environment(self.env))

        elif isinstance(stmt, WhileStmt):
            while True:
                cond = self.evaluate(stmt.condition)
                if not isinstance(cond, bool):
                    raise KernTypeError(
                        f"'while' condition must be 'bool', got '{type(cond).__name__}'",
                        stmt.line,
                        stmt.column,
                    )
                if not cond:
                    break
                self._execute_block(stmt.body, Environment(self.env))

        elif isinstance(stmt, ForStmt):
            previous = self.env
            self.env = Environment(previous)
            try:
                self.execute(stmt.init)
                while True:
                    cond = self.evaluate(stmt.condition)
                    if not isinstance(cond, bool):
                        raise KernTypeError(f"'for' condition must be 'bool', got '{type(cond).__name__}'", stmt.line, stmt.column)
                    if not cond:
                        break
                    self._execute_block(stmt.body, Environment(self.env))
                    self.execute(stmt.step)
            finally:
                self.env = previous

        elif isinstance(stmt, FnDeclStmt):
            if stmt.name in self.functions or stmt.name in BUILTINS:
                raise KernNameError(f"Function '{stmt.name}' is already defined", stmt.line, stmt.column)
            self.functions[stmt.name] = stmt

        elif isinstance(stmt, ReturnStmt):
            val = self.evaluate(stmt.value) if stmt.value is not None else None
            raise ReturnSignal(val)

        elif isinstance(stmt, ExprStmt):
            self.evaluate(stmt.expr)

        elif isinstance(stmt, ImportStmt):
            from .lexer import Lexer
            from .parser import Parser

            mod_file = Path(stmt.module_path)
            if not mod_file.is_absolute():
                mod_file = (self.base_dir / mod_file).resolve()
            if mod_file.suffix == "":
                mod_file = mod_file.with_suffix(".krn")

            if not mod_file.exists():
                raise KernRuntimeError(f"Module '{stmt.module_path}' not found", stmt.line, stmt.column)

            if mod_file not in self._loaded_modules:
                mod_code = mod_file.read_text(encoding="utf-8")
                mod_tokens = Lexer(mod_code).tokenize()
                mod_ast = Parser(mod_tokens).parse()

                mod_interp = Interpreter(base_dir=mod_file.parent)
                mod_interp._loaded_modules = self._loaded_modules
                self._loaded_modules[mod_file] = mod_interp
                mod_interp.run(mod_ast)
            else:
                mod_interp = self._loaded_modules[mod_file]

            if stmt.names is None:
                for fn_name, fn_node in mod_interp.functions.items():
                    self.functions[fn_name] = fn_node
                for var_name, var_val in mod_interp.global_env.values.items():
                    self.global_env.values[var_name] = var_val
                    if var_name in mod_interp.global_env.types:
                        self.global_env.types[var_name] = mod_interp.global_env.types[var_name]
            else:
                for name in stmt.names:
                    if name in mod_interp.functions:
                        self.functions[name] = mod_interp.functions[name]
                    elif name in mod_interp.global_env.values:
                        self.global_env.values[name] = mod_interp.global_env.values[name]
                        if name in mod_interp.global_env.types:
                            self.global_env.types[name] = mod_interp.global_env.types[name]
                    else:
                        raise KernNameError(
                            f"Cannot import '{name}' from '{stmt.module_path}'",
                            stmt.line,
                            stmt.column,
                        )

        elif isinstance(stmt, CheckStmt):
            res = self.evaluate(stmt.condition)
            if not isinstance(res, bool):
                raise KernTypeError(f"'check' expects a boolean expression, got '{type(res).__name__}'", stmt.line, stmt.column)
            if not res:
                raise KernRuntimeError("Check failed!", stmt.line, stmt.column)
            self.checks_passed += 1

        elif isinstance(stmt, AlgoStmt):
            prev_ops = self.ops_count
            prev_checks = self.checks_passed
            self.ops_count = 0
            self.checks_passed = 0

            start_time = time.perf_counter()
            algo_env = Environment(self.env)
            self._execute_block(stmt.body, algo_env)
            elapsed_ms = (time.perf_counter() - start_time) * 1000

            print(f"[algo: {stmt.name}] Time: {elapsed_ms:.3f} ms | Ops: {self.ops_count} | Checks: {self.checks_passed} passed")

            self.ops_count = prev_ops + self.ops_count
            self.checks_passed = prev_checks

        else:
            raise KernRuntimeError(f"Unknown statement: {type(stmt).__name__}", stmt.line, stmt.column)

    def _execute_block(self, statements: list[Stmt], env: Environment) -> None:
        previous = self.env
        self.env = env
        try:
            for stmt in statements:
                self.execute(stmt)
        finally:
            self.env = previous

    def evaluate(self, expr: Expr) -> Any:
        if isinstance(expr, LiteralNode):
            return expr.value

        elif isinstance(expr, VarAccessNode):
            return self.env.get(expr.name, expr.line, expr.column)

        elif isinstance(expr, UnaryOpNode):
            val = self.evaluate(expr.operand)
            if expr.op == TokenType.MINUS:
                if isinstance(val, bool) or not isinstance(val, (int, float)):
                    raise KernTypeError(
                        f"Unary '-' requires numeric operand, got '{type(val).__name__}'",
                        expr.line,
                        expr.column,
                    )
                return -val
            elif expr.op == TokenType.NOT:
                if not isinstance(val, bool):
                    raise KernTypeError(
                        f"Unary '!' requires 'bool' operand, got '{type(val).__name__}'",
                        expr.line,
                        expr.column,
                    )
                return not val
            else:
                raise KernRuntimeError(f"Unknown unary operator: {expr.op}", expr.line, expr.column)

        elif isinstance(expr, BinaryOpNode):
            if expr.op == TokenType.AND:
                left = self.evaluate(expr.left)
                if not isinstance(left, bool):
                    raise KernTypeError("Left operand of '&&' must be 'bool'", expr.line, expr.column)
                if not left:
                    return False
                right = self.evaluate(expr.right)
                if not isinstance(right, bool):
                    raise KernTypeError("Right operand of '&&' must be 'bool'", expr.line, expr.column)
                return right

            elif expr.op == TokenType.OR:
                left = self.evaluate(expr.left)
                if not isinstance(left, bool):
                    raise KernTypeError("Left operand of '||' must be 'bool'", expr.line, expr.column)
                if left:
                    return True
                right = self.evaluate(expr.right)
                if not isinstance(right, bool):
                    raise KernTypeError("Right operand of '||' must be 'bool'", expr.line, expr.column)
                return right

            left, right = self.evaluate(expr.left), self.evaluate(expr.right)

            if expr.op == TokenType.PLUS:
                return left + right
            elif expr.op == TokenType.MINUS:
                return left - right
            elif expr.op == TokenType.MUL:
                return left * right
            elif expr.op == TokenType.DIV:
                if right == 0:
                    raise KernRuntimeError("Can't divide by zero!", expr.line, expr.column)
                return left / right
            elif expr.op == TokenType.MOD:
                if right == 0:
                    raise KernRuntimeError("Can't divide by zero!", expr.line, expr.column)
                return left % right
            elif expr.op == TokenType.EQ:
                return left == right
            elif expr.op == TokenType.NEQ:
                return left != right
            elif expr.op in (TokenType.LT, TokenType.GT, TokenType.LTE, TokenType.GTE):
                try:
                    if expr.op == TokenType.LT:
                        return left < right
                    elif expr.op == TokenType.GT:
                        return left > right
                    elif expr.op == TokenType.LTE:
                        return left <= right
                    elif expr.op == TokenType.GTE:
                        return left >= right
                except TypeError:
                    raise KernTypeError(
                        f"Cannot compare '{type(left).__name__}' and '{type(right).__name__}'",
                        expr.line,
                        expr.column,
                    )
            else:
                raise KernRuntimeError(f"Unknown operator: {expr.op}", expr.line, expr.column)

        elif isinstance(expr, ArrayLiteralNode):
            return [self.evaluate(el) for el in expr.elements]

        elif isinstance(expr, IndexAccessNode):
            target, idx = self.evaluate(expr.target), self.evaluate(expr.index)
            if not isinstance(target, (list, str)):
                raise KernTypeError(f"Cannot index type '{type(target).__name__}'", expr.line, expr.column)
            if isinstance(idx, bool) or not isinstance(idx, int):
                raise KernTypeError(f"Array index must be 'int', got '{type(idx).__name__}'", expr.line, expr.column)
            if idx < 0 or idx >= len(target):
                raise KernRuntimeError(f"Index {idx} out of bounds for length {len(target)}", expr.line, expr.column)
            return target[idx]

        elif isinstance(expr, CallExprNode):
            args = [self.evaluate(arg) for arg in expr.args]

            if expr.func_name in BUILTINS:
                return BUILTINS[expr.func_name](args, expr.line, expr.column)

            elif expr.func_name in self.functions:
                fn_stmt = self.functions[expr.func_name]
                if len(args) != len(fn_stmt.params):
                    raise KernRuntimeError(
                        f"Function '{fn_stmt.name}' expects {len(fn_stmt.params)} arguments, got {len(args)}",
                        expr.line,
                        expr.column,
                    )

                fn_env = Environment(self.global_env)
                for param, arg_val in zip(fn_stmt.params, args):
                    if param.type_spec is not None:
                        self._check_type(arg_val, param.type_spec, expr.line, expr.column)
                    fn_env.define(param.name, arg_val, param.type_spec, expr.line, expr.column)

                try:
                    self._execute_block(fn_stmt.body, fn_env)
                except ReturnSignal as ret:
                    if fn_stmt.return_type is not None:
                        self._check_type(ret.value, fn_stmt.return_type, expr.line, expr.column)
                    return ret.value

                if fn_stmt.return_type is not None:
                    raise KernTypeError(
                        f"Function '{fn_stmt.name}' must return '{fn_stmt.return_type.base_type}', got nothing",
                        expr.line,
                        expr.column,
                    )
                return None

            else:
                raise KernRuntimeError(f"Unknown function: '{expr.func_name}'", expr.line, expr.column)

        elif isinstance(expr, SliceAccessNode):
            target = self.evaluate(expr.target)
            if not isinstance(target, (list, str)):
                raise KernTypeError(f"Cannot slice type '{type(target).__name__}'", expr.line, expr.column)

            start = self.evaluate(expr.start) if expr.start is not None else None
            end = self.evaluate(expr.end) if expr.end is not None else None

            if start is not None and (isinstance(start, bool) or not isinstance(start, int)):
                raise KernTypeError(f"Slice start must be 'int', got '{type(start).__name__}'", expr.line, expr.column)
            if end is not None and (isinstance(end, bool) or not isinstance(end, int)):
                raise KernTypeError(f"Slice end must be 'int', got '{type(end).__name__}'", expr.line, expr.column)

            return target[start:end]


        elif isinstance(expr, MethodCallNode):
            target = self.evaluate(expr.target)
            args = [self.evaluate(arg) for arg in expr.args]

            if expr.method_name == "isdigit":
                if not isinstance(target, str):
                    raise KernTypeError(
                        f"Method 'isdigit' is only supported on 'str', got '{type(target).__name__}'",
                        expr.line,
                        expr.column,
                    )
                if args:
                    raise KernRuntimeError(
                        f"'isdigit' takes 0 arguments, got {len(args)}",
                        expr.line,
                        expr.column,
                    )
                return target.isdigit()

            elif expr.method_name == "len":
                if len(args) != 1:
                    raise KernRuntimeError(f"'len' expects exactly 1 argument, got {len(args)}", expr.line, expr.column)
                if not isinstance(args[0], (list, str)):
                    raise KernTypeError(f"'len' expects array or str, got '{type(args[0]).__name__}'", expr.line, expr.column)
                return len(args[0])

            elif expr.method_name == "sort":
                if not isinstance(target, list):
                    raise KernTypeError(f"Method 'sort' is only supported on arrays, got '{type(target).__name__}'", expr.line, expr.column)
                if args:
                    raise KernRuntimeError(f"'sort' takes 0 arguments, got '{len(args)}'", expr.line, expr.column)
                try:
                    target.sort()
                except TypeError:
                    raise KernTypeError("Cannot sort array with incompatible element types", expr.line, expr.column)
                return None

            elif expr.method_name == "reverse":
                if not isinstance(target, list):
                    raise KernTypeError(f"Method 'reverse' is only supported on arrays, got '{type(target).__name__}'", expr.line, expr.column)
                if args:
                    raise KernRuntimeError(f"'reverse' takes 0 arguments, got '{len(args)}'", expr.line, expr.column)
                target.reverse()
                return None

            raise KernRuntimeError(
                f"Unknown method '{expr.method_name}' for type '{type(target).__name__}'",
                expr.line,
                expr.column,
            )


        else:
            raise KernRuntimeError(f"Unknown expression: {type(expr).__name__}", expr.line, expr.column)


    def _get_location(self, node: Expr) -> Any:
        if isinstance(node, VarAccessNode) or isinstance(node, IndexAccessNode):
            return self.evaluate(node)
        else:
            raise KernSyntaxError("Invalid target location", node.line, node.column)

    def _set_location(self, node: Expr, value: Any) -> None:
        if isinstance(node, VarAccessNode):
            spec = self.env.get_type_spec(node.name)
            if spec is not None:
                self._check_type(value, spec, node.line, node.column)
            self.env.assign(node.name, value, node.line, node.column)

        elif isinstance(node, IndexAccessNode):
            target = self.evaluate(node.target)
            idx = self.evaluate(node.index)
            if not isinstance(target, list):
                raise KernTypeError(
                    f"Cannot assign to index of type '{type(target).__name__}'",
                    node.line,
                    node.column,
                )

            if isinstance(idx, bool) or not isinstance(idx, int):
                raise KernTypeError(
                    f"Array index must be 'int', got '{type(idx).__name__}'",
                    node.line,
                    node.column,
                )

            if idx < 0 or idx >= len(target):
                raise KernRuntimeError(
                    f"Index {idx} out of bounds for length {len(target)}",
                    node.line,
                    node.column,
                )

            if isinstance(node.target, VarAccessNode):
                spec = self.env.get_type_spec(node.target.name)
                if spec is not None and spec.elem_type is not None:
                    self._check_type(value, TypeSpec(spec.elem_type), node.line, node.column)

            target[idx] = value


    def _check_type(self, value: Any, spec: TypeSpec, line: int, column: int) -> None:
        type_map: dict[str, type] = {
            "int": int,
            "float": float,
            "str": str,
            "bool": bool,
            "list": list,
            "array": list,
        }
        if spec.base_type == "int":
            if isinstance(value, bool) or not isinstance(value, int):
                raise KernTypeError(
                    f"Expected type 'int', got '{type(value).__name__}'",
                    line,
                    column,
                )
            return

        expected = type_map.get(spec.base_type)
        if expected is not None and not isinstance(value, expected):
            raise KernTypeError(
                f"Expected type '{spec.base_type}', got '{type(value).__name__}'",
                line,
                column,
            )
        
        if spec.base_type == "array" and spec.elem_type is not None:
            for item in value:
                self._check_type(item, TypeSpec(spec.elem_type), line, column)

