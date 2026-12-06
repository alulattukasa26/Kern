from src.kern.lexer import Lexer
from src.kern.parser import Parser
from src.kern.interpreter import Interpreter
from src.kern.errors import KernError

def main() -> None:
    code = """
    fn partition(array[int] arr, int low, int high) -> int {
        make int pivot = arr[high]
        make int i = low - 1

        for [var j = low, j < high, j += 1] {
            if [arr[j] <= pivot] {
                i += 1
                swap(arr[i], arr[j])
            }
        }

        swap(arr[i + 1], arr[high])
        return i + 1
    }

    fn quick_sort(array[int] arr, int low, int high) {
        if [low < high] {
            make int pi = partition(arr, low, high)
            quick_sort(arr, low, pi - 1)
            quick_sort(arr, pi + 1, high)
        }
    }

    make array[int] data = [38, 27, 43, 3, 9, 82, 10]
    quick_sort(data, 0, len(data) - 1)
    output data // [3, 9, 10, 27, 38, 43, 82]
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
