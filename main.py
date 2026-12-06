from src.kern.lexer import Lexer
from src.kern.parser import Parser
from src.kern.interpreter import Interpreter
from src.kern.errors import KernError

def main() -> None:
    code = """
    output("Line 1\nLine 2\tTabbed", end="\n---\n", flush=true)
    output("Hello", end=" ")
    output("Kern!")

    make array[int] dup = [5, 2, 5, 1, 2, 9]
    output set(dup)             // [5, 2, 1, 9]
    output sort(dup)            // [1, 2, 2, 5, 5, 9]
    output reverse(dup)         // [9, 2, 1, 5, 2, 5]

    dup.sort()
    output dup                  // [1, 2, 2, 5, 5, 9]

    output ord("A")             // 65
    output chr(66)              // B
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
