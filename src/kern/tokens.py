from enum import Enum, auto
from dataclasses import dataclass
from typing import Any

class TokenType(Enum):
    # Ключевые слова:
    VAR = auto()
    MAKE = auto()
    SWAP = auto()
    MIN = auto()
    MAX = auto()
    IF = auto()
    ELSE = auto()
    WHILE = auto()
    FOR = auto()
    OUTPUT = auto()
    FN = auto()
    RETURN = auto()
    ARROW = auto()
    TRUE = auto()
    FALSE = auto()
    LEN = auto()
    FROM = auto()
    TAKE = auto()


    # Типы данных:
    TYPE_INT = auto()
    TYPE_FLOAT = auto()
    TYPE_STR = auto()
    TYPE_BOOL = auto()
    TYPE_LIST = auto()
    TYPE_ARRAY = auto()

    # Литералы и имена:
    IDENT = auto()
    INT = auto()
    FLOAT = auto()
    STRING = auto()
    BOOL = auto()

    # Операторы:
    # Однисимвольные
    ASSIGN = auto()
    PLUS = auto()
    MINUS = auto()
    MUL = auto()
    DIV = auto()
    MOD = auto()
    LT = auto()
    GT = auto()
    DOT = auto()
    # Двухсимвольные
    EQ = auto()
    NEQ = auto()
    LTE = auto()
    GTE = auto()
    INC = auto()
    DEC = auto()
    PLUS_ASSIGN = auto()
    MINUS_ASSIGN = auto()

    # Логические
    AND = auto()
    OR = auto()
    NOT = auto()

    # Разделители и спецтокены:
    LPAREN = auto()
    RPAREN = auto()
    LBRACKET = auto()
    RBRACKET = auto()
    LBRACE = auto()
    RBRACE = auto()
    COLON = auto()
    COMMA = auto()
    NEWLINE = auto()
    EOF = auto()

@dataclass(frozen=True)
class Token:
    type: TokenType
    value: Any
    line: int
    column: int

KEYWORDS: dict[str, TokenType] = {
    # Ключевые слова:
    "var": TokenType.VAR,
    "make": TokenType.MAKE,
    "swap": TokenType.SWAP,
    "min": TokenType.MIN,
    "max": TokenType.MAX,
    "if": TokenType.IF,
    "else": TokenType.ELSE,
    "while": TokenType.WHILE,
    "for": TokenType.FOR,
    "output": TokenType.OUTPUT,
    "fn": TokenType.FN,
    "return": TokenType.RETURN,
    "true": TokenType.BOOL,
    "false": TokenType.BOOL,
    "len": TokenType.LEN,
    "from": TokenType.FROM,
    "take": TokenType.TAKE,


    # Типы данных:
    "int": TokenType.TYPE_INT,
    "float": TokenType.TYPE_FLOAT,
    "str": TokenType.TYPE_STR,
    "bool": TokenType.TYPE_BOOL,
    "list": TokenType.TYPE_LIST,
    "array": TokenType.TYPE_ARRAY
}

ONE_CHAR_TOKENS: dict[str, TokenType] = {
    # Операторы:
    "=": TokenType.ASSIGN,
    "+": TokenType.PLUS,
    "-": TokenType.MINUS,
    "*": TokenType.MUL,
    "/": TokenType.DIV,
    "%": TokenType.MOD,
    "<": TokenType.LT,
    ">": TokenType.GT,

    # Логические операторы:
    "!": TokenType.NOT,
    
    # Разделители:
    "(": TokenType.LPAREN,
    ")": TokenType.RPAREN,
    "[": TokenType.LBRACKET,
    "]": TokenType.RBRACKET,
    "{": TokenType.LBRACE,
    "}": TokenType.RBRACE,
    ":": TokenType.COLON,
    ",": TokenType.COMMA,
    ".": TokenType.DOT
}

TWO_CHAR_TOKENS: dict[str, TokenType] = {
    "&&": TokenType.AND,
    "||": TokenType.OR,
    "==": TokenType.EQ,
    "!=": TokenType.NEQ,
    "<=": TokenType.LTE,
    ">=": TokenType.GTE,
    "+=": TokenType.PLUS_ASSIGN,
    "-=": TokenType.MINUS_ASSIGN,
    "--": TokenType.DEC,
    "++": TokenType.INC,
    "->": TokenType.ARROW
}