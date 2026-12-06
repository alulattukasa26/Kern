from ..src.kern.lexer import Lexer
from ..src.kern.parser import Parser
from ..src.kern.interpreter import Interpreter
from ..src.kern.errors import KernError

def main() -> None:
    code = """
    make int n = 5
    make int res = 1

    for [var i = 1, i <= n, i = i + 1] {
        res = res * i
    }

    output res
    """

    try:
        lexer = Lexer(code)
        tokens = lexer.tokenize()

        parser = Parser(tokens)
        ast = parser.parse()

        interpreter = Interpreter()
        interpreter.run(ast)

    except KernError as e:
        print(f"Ошибка Kern: {e}")

if __name__ == "__main__":
    main()
