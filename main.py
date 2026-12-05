from src.kern.lexer import Lexer
from src.kern.parser import Parser
from src.kern.errors import KernError
from src.kern.interpreter import Interpreter

code = """
make int x = 10 + 2 * 3
var y = (x - 4) / 2
output y
"""

try:
    lexer = Lexer(code)
    tokens = lexer.tokenize()
    parser = Parser(tokens)
    ast = parser.parse()

    Interpreter().run(ast)

except KernError as e:
    print(f"Ошибка Kern: {e}")
