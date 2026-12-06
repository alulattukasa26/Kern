import sys
from pathlib import Path
from src.kern.lexer import Lexer
from src.kern.parser import Parser
from src.kern.interpreter import Interpreter
from src.kern.errors import KernError

def run_file(filepath: str) -> None:
    path = Path(filepath)
    if not path.exists():
        print(f"Ошибка: файл '{filepath}' не найден.")
        sys.exit(1)
    if path.suffix != ".krn":
        print(f"Предупреждение: рекомендуется использовать расширение '.krn' (получено '{path.suffix}').")

    code = path.read_text(encoding="utf-8")

    try:
        lexer = Lexer(code)
        tokens = lexer.tokenize()

        parser = Parser(tokens)
        ast = parser.parse()

        interpreter = Interpreter()
        interpreter.run(ast)
    except KernError as e:
        print(f"Ошибка Kern ({path.name}): {e}")
        sys.exit(1)

def main() -> None:
    if len(sys.argv) < 2:
        print("Использование: py main.py <файл.krn>")
        sys.exit(1)
    run_file(sys.argv[1])

if __name__ == "__main__":
    main()

