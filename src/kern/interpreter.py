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
)
from .errors import (
    KernRuntimeError,
    KernTypeError,
    KernNameError,
)
from .tokens import TokenType


class Interpreter:
    def __init__(self) -> None:
        self.variables: dict[str, Any] = {}
        self.strict_types: dict[str, TypeSpec] = {}

    def run(self, statements: list[Stmt]) -> None:
        for stmt in statements:
            self.execute(stmt)

    def execute(self, stmt: Stmt) -> None:
        if isinstance(stmt, VarDeclStmt):
            if stmt.name in self.variables:
                raise KernNameError(
                    f"You cannot redeclare a variable that has already been created ({stmt.name})",
                    stmt.line,
                    stmt.column,
                )
            val = self.evaluate(stmt.value)
            if stmt.type_spec is not None:
                self._check_type(val, stmt.type_spec, stmt.line, stmt.column)
                self.strict_types[stmt.name] = stmt.type_spec
            self.variables[stmt.name] = val

        elif isinstance(stmt, OutputStmt):
            val = self.evaluate(stmt.value)
            print(val)

        else:
            raise KernRuntimeError(f"Unknown statement: {type(stmt).__name__}", stmt.line, stmt.column)

    def evaluate(self, expr: Expr) -> Any:
        if isinstance(expr, LiteralNode):
            return expr.value

        elif isinstance(expr, VarAccessNode):
            if expr.name not in self.variables:
                raise KernNameError(f"Unknown variable '{expr.name}'", expr.line, expr.column)
            return self.variables[expr.name]

        elif isinstance(expr, BinaryOpNode):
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
            else:
                raise KernRuntimeError(f"Unknown operator: {expr.op}", expr.line, expr.column)

        else:
            raise KernRuntimeError(f"Unknown expression: {type(expr).__name__}", expr.line, expr.column)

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
