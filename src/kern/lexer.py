### IMPORTS ###
from .tokens import (
    TokenType, 
    Token, 
    TWO_CHAR_TOKENS, 
    ONE_CHAR_TOKENS, 
    KEYWORDS
)
from .errors import KernSyntaxError

# SOME FUNCTIONS ARE NOT EXPLAINED #

class Lexer:
    def __init__(self, source: str):
        self.source = source
        self.pos = 0
        self.line = 1
        self.column = 1
    
    def _current(self) -> str:
        return self.source[self.pos] if self.pos < len(self.source) else ""

    def _peek(self) -> str:
        return self.source[self.pos + 1] if self.pos + 1 < len(self.source) else ""

    def _advance(self) -> str:
        char = self._current()
        self.pos += 1
        if char == '\n':
            self.line += 1
            self.column = 1
        else:
            self.column += 1
        return char

    def tokenize(self) -> list[Token]:
        tokens: list[Token] = []
        while self.pos < len(self.source):
            char = self._current()
            if char in [" ", "\t", "\r"]:
                self._advance()
                continue

            elif char == "\n":
                line = self.line
                col = self.column
                self._advance()
                tokens.append(Token(TokenType.NEWLINE, "\n", line, col))

            elif char == "/" and self._peek() == "/":
                while self._current() != "\n" and self._current() != "":
                    self._advance()

            elif char.isdigit():
                line, col = self.line, self.column
                num_str = ""
                has_dot = False
                while self._current().isdigit() or (self._current() == "." and not has_dot and self._peek().isdigit()):
                    if self._current() == ".":
                        has_dot = True
                    num_str += self._advance()
                if has_dot:
                    tokens.append(Token(TokenType.FLOAT, float(num_str), line, col))
                else:
                    tokens.append(Token(TokenType.INT, int(num_str), line, col))

            elif char in ('"', "'"):
                quote = char
                line, col = self.line, self.column
                self._advance()
                text = ""
                escape_map = {
                    "n": "\n",
                    "t": "\t",
                    "r": "\r",
                    "\\": "\\",
                    '"': '"',
                    "'": "'",
                }
                while self._current() != quote and self._current() != "":
                    if self._current() == "\\":
                        self._advance()
                        esc = self._advance()
                        if esc == "":
                            raise KernSyntaxError("Unterminated escape sequence", line, col)
                        text += escape_map.get(esc, "\\" + esc)
                    else:
                        text += self._advance()
                if self._current() == "":
                    raise KernSyntaxError("Unterminated string", line, col)
                else:
                    self._advance()
                    tokens.append(Token(TokenType.STRING, text, line, col))
            
            elif char.isalpha() or char == "_":
                line, col = self.line, self.column
                word = ""
                while self._current().isalnum() or self._current() == "_":
                    word += self._advance()
                token_type = KEYWORDS.get(word, TokenType.IDENT)
                if token_type == TokenType.BOOL:
                    tokens.append(Token(TokenType.BOOL, word == "true", line, col))
                else:
                    tokens.append(Token(token_type, word, line, col))


            elif char + self._peek() in TWO_CHAR_TOKENS:
                line, col = self.line, self.column
                op = char + self._peek()
                self._advance()
                self._advance()
                tokens.append(Token(TWO_CHAR_TOKENS[op], op, line, col))

            elif char in ONE_CHAR_TOKENS:
                line, col = self.line, self.column
                self._advance()
                tokens.append(Token(ONE_CHAR_TOKENS[char], char, line, col))

            else:
                raise KernSyntaxError(f"Unexpected char: '{char}'", self.line, self.column)
        tokens.append(Token(TokenType.EOF, None, self.line, self.column))
        return tokens    