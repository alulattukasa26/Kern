from src.kern.lexer import Lexer
from src.kern.parser import Parser
from src.kern.errors import KernError
from src.kern.interpreter import Interpreter

code = """
make array[int] arr1 = [5, 5, 1, 3, 85, 22, 333]
swap(arr1[0], arr1[2])
output arr1[0]
output min(arr1)
output max(arr1)
"""

try:
    lexer = Lexer(code)
    tokens = lexer.tokenize()
    parser = Parser(tokens)
    ast = parser.parse()

    Interpreter().run(ast)

except KernError as e:
    print(f"Ошибка Kern: {e}")
