from src.kern.lexer import Lexer
from src.kern.parser import Parser
from src.kern.interpreter import Interpreter
from src.kern.errors import KernError

def main() -> None:
    code = """
    make array[int] nums = [10, 20, 30, 40, 50]
    make int total = 0

    for [var i = 0, i < len(nums), i += 1] {
        total += nums[i]
    }

    output total        // 150
    output nums[1:4]    // [20, 30, 40]
    output nums[:2]     // [10, 20]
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
