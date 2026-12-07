### IMPORTS ###
from enum import Enum, auto
from dataclasses import dataclass
from typing import Any

# SOME FUNCTIONS ARE NOT EXPLAINED #

### TokenType Enum class/
class TokenType(Enum):
    # KEYWORDS:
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
    CONST = auto()
    ALGO = auto()
    CHECK = auto()

    # DATA TYPES:
    TYPE_INT = auto()
    TYPE_FLOAT = auto()
    TYPE_STR = auto()
    TYPE_BOOL = auto()
    TYPE_LIST = auto()
    TYPE_ARRAY = auto()

    # LITERALS AND NAMES (FOR VARS):
    IDENT = auto()
    INT = auto()
    FLOAT = auto()
    STRING = auto()
    BOOL = auto()

    # OPs:
    # SINGLE-CHAR
    ASSIGN = auto()
    PLUS = auto()
    MINUS = auto()
    MUL = auto()
    DIV = auto()
    MOD = auto()
    LT = auto()
    GT = auto()
    DOT = auto()
    # TWO-CHAR
    EQ = auto()
    NEQ = auto()
    LTE = auto()
    GTE = auto()
    INC = auto()
    DEC = auto()
    PLUS_ASSIGN = auto()
    MINUS_ASSIGN = auto()

    # LOGICS
    AND = auto()
    OR = auto()
    NOT = auto()

    # SEPARATORS AND SPECIAL TOKENS:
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
    # MAIN KEYWORDS:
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
    "const": TokenType.CONST,
    "algo": TokenType.ALGO,
    "check": TokenType.CHECK,

    # DATA TYPES:
    "int": TokenType.TYPE_INT,
    "float": TokenType.TYPE_FLOAT,
    "str": TokenType.TYPE_STR,
    "bool": TokenType.TYPE_BOOL,
    "list": TokenType.TYPE_LIST,
    "array": TokenType.TYPE_ARRAY
}

ONE_CHAR_TOKENS: dict[str, TokenType] = {
    # OPERATORS:
    "=": TokenType.ASSIGN,
    "+": TokenType.PLUS,
    "-": TokenType.MINUS,
    "*": TokenType.MUL,
    "/": TokenType.DIV,
    "%": TokenType.MOD,
    "<": TokenType.LT,
    ">": TokenType.GT,

    # LOGICS OPERATORS:
    "!": TokenType.NOT,
    
    # SEPARATORS:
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
    # LOGICS:
    "&&": TokenType.AND,
    "||": TokenType.OR,
    # CHECKS:
    "==": TokenType.EQ, # Equal (comparisons)
    "!=": TokenType.NEQ,
    "<=": TokenType.LTE,
    ">=": TokenType.GTE,

    # FAST OPERATORS:
    "+=": TokenType.PLUS_ASSIGN,
    "-=": TokenType.MINUS_ASSIGN,
    "--": TokenType.DEC,
    "++": TokenType.INC,

    # OUTPUT TYPE
    "->": TokenType.ARROW
}