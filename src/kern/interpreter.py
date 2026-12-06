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
    IfStmt
)
from .errors import (
    KernRuntimeError,
    KernTypeError,
    KernNameError,
    KernSyntaxError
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
            print(val)

        elif isinstance(stmt, IfStmt):
            cond = self.evaluate(stmt.condition)
            if not isinstance(cond, bool):
                raise KernTypeError(f"'if' condition must be 'bool', got '{type(cond).__name__}'", stmt.line, stmt.column)
            if cond:
                for s in stmt.then_block:
                    self.execute(s)
            elif stmt.else_block is not None:
                for s in stmt.else_block:
                    self.execute(s)

        elif isinstance(stmt, WhileStmt):
            while True:
                cond = self.evaluate(stmt.condition)
                if not isinstance(cond, bool):
                    raise KernTypeError(f"'while' condition must be 'bool', got '{type(cond).__name__}'", stmt.line, stmt.column)
                if not cond:
                    break
                for s in stmt.body:
                    self.execute(s)

        elif isinstance(stmt, ForStmt):
            self.execute(stmt.init)
            while True:
                cond = self.evaluate(stmt.condition)
                if not isinstance(cond, bool):
                    raise KernTypeError(f"'for' condition must be 'bool', got '{type(cond).__name__}'", stmt.line, stmt.column)
                if not cond:
                    break
                for s in stmt.body:
                    self.execute(s)
                self.execute(stmt.step)


        else:
            raise KernRuntimeError(f"Unknown statement: {type(stmt).__name__}", stmt.line, stmt.column)

    def evaluate(self, expr: Expr) -> Any:
        if isinstance(expr, LiteralNode):
            return expr.value

        elif isinstance(expr, VarAccessNode):
            if expr.name not in self.variables:
                raise KernNameError(f"Unknown variable '{expr.name}'", expr.line, expr.column)
            return self.variables[expr.name]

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
            if expr.func_name in ("min", "max"):
                if not args:
                    raise KernRuntimeError(f"'{expr.func_name}' expects at least 1 argument", expr.line, expr.column)
                if len(args) == 1 and isinstance(args[0], list):
                    items = args[0]
                else:
                    items = args
                if not items:
                    raise KernRuntimeError(f"Cannot find {expr.func_name} of an empty array", expr.line, expr.column)
                try:
                    return min(items) if expr.func_name == "min" else max(items)
                except TypeError:
                    raise KernTypeError(f"Cannot compare incompatible types in '{expr.func_name}'", expr.line, expr.column)
            else:
                raise KernRuntimeError(f"Unknown function: '{expr.func_name}'", expr.line, expr.column)

        else:
            raise KernRuntimeError(f"Unknown expression: {type(expr).__name__}", expr.line, expr.column)


    def _get_location(self, node: Expr) -> Any:
        if isinstance(node, VarAccessNode) or isinstance(node, IndexAccessNode):
            return self.evaluate(node)
        else:
            raise KernSyntaxError("Invalid target location", node.line, node.column)

    def _set_location(self, node: Expr, value: Any) -> None:
        if isinstance(node, VarAccessNode):
            if node.name not in self.variables:
                raise KernNameError(f"Undefined variable '{node.name}'", node.line, node.column)
            if node.name in self.strict_types:
                self._check_type(value, self.strict_types[node.name], node.line, node.column)
            self.variables[node.name] = value
        elif isinstance(node, IndexAccessNode):
            target = self.evaluate(node.target)
            idx = self.evaluate(node.index)
            if not isinstance(target, list):
                raise KernTypeError(f"Cannot assign to index of type '{type(target).__name__}'", node.line, node.column)

            if isinstance(idx, bool) or not isinstance(idx, int):
                raise KernTypeError(f"Array index must be 'int', got '{type(idx).__name__}'", node.line, node.column)

            # IndexOutError
            if idx < 0 or idx >= len(target):
                raise KernRuntimeError(f"Index {idx} out of bounds for length {len(target)}", node.line, node.column)
            
            if isinstance(node.target, VarAccessNode) and node.target.name in self.strict_types:
                spec = self.strict_types[node.target.name]
                if spec.elem_type is not None:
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

