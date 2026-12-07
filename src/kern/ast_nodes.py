### IMPORTS ###
from dataclasses import dataclass
from typing import Any
from .tokens import TokenType

# SOME FUNCTIONS ARE NOT EXPLAINED #

@dataclass(frozen=True, kw_only=True)
class ASTNode:
    line: int = 0
    column: int = 0

class Expr(ASTNode):
    pass

class Stmt(ASTNode):
    pass

@dataclass(frozen=True)
class TypeSpec:
    base_type: str
    elem_type: str | None = None

# Узлы выражение Expr
@dataclass(frozen=True)
class LiteralNode(Expr):
    value: Any

@dataclass(frozen=True)
class VarAccessNode(Expr):
    name: str

@dataclass(frozen=True)
class BinaryOpNode(Expr):
    left: Expr
    op: TokenType
    right: Expr

@dataclass(frozen=True)
class UnaryOpNode(Expr):
    op: TokenType
    operand: Expr

@dataclass(frozen=True)
class ArrayLiteralNode(Expr):
    elements: list[Expr]

@dataclass(frozen=True)
class IndexAccessNode(Expr):
    target: Expr
    index: Expr

@dataclass(frozen=True)
class SliceAccessNode(Expr):
    target: Expr
    start: Expr | None
    end: Expr | None

@dataclass(frozen=True)
class CallExprNode(Expr):
    func_name: str
    args: list[Expr]

@dataclass(frozen=True)
class MethodCallNode(Expr):
    target: Expr
    method_name: str
    args: list[Expr]


# Узлы инструкций Stmt
@dataclass(frozen=True)
class VarDeclStmt(Stmt):
    name: str
    value: Expr
    type_spec: TypeSpec | None = None
    is_const: bool = False

@dataclass(frozen=True)
class AssignStmt(Stmt):
    target: Expr
    value: Expr

@dataclass(frozen=True)
class SwapStmt(Stmt):
    left: Expr
    right: Expr

@dataclass(frozen=True)
class OutputStmt(Stmt):
    value: Expr
    end: Expr | None = None
    flush: Expr | None = None

@dataclass(frozen=True)
class IfStmt(Stmt):
    condition: Expr
    then_block: list[Stmt]
    else_block: list[Stmt]

@dataclass(frozen=True)
class WhileStmt(Stmt):
    condition: Expr
    body: list[Stmt]

@dataclass(frozen=True)
class ForStmt(Stmt):
    init: Stmt
    condition: Expr
    step: Stmt
    body: list[Stmt]

@dataclass(frozen=True)
class Param:
    name: str
    type_spec: TypeSpec | None = None

@dataclass(frozen=True)
class FnDeclStmt(Stmt):
    name: str
    params: list[Param]
    return_type: TypeSpec | None
    body: list[Stmt]

@dataclass(frozen=True)
class ReturnStmt(Stmt):
    value: Expr | None = None

@dataclass(frozen=True)
class ExprStmt(Stmt):
    expr: Expr

@dataclass(frozen=True)
class ImportStmt(Stmt):
    module_path: str
    names: list[str] | None

@dataclass(frozen=True)
class CheckStmt(Stmt):
    condition: Expr

@dataclass(frozen=True)
class AlgoStmt(Stmt):
    name: str
    body: list[Stmt]

