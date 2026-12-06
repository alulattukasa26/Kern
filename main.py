from src.kern.lexer import Lexer
from src.kern.parser import Parser
from src.kern.interpreter import Interpreter
from src.kern.errors import KernError

def main() -> None:
    code = """
    fn fact(int n) -> int {
        if [n <= 1] {
            return 1
        }
        return n * fact(n - 1)
    }

    output fact(5)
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
