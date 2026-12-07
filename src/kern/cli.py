### IMPORTS ###
# Import sys to access command-line arguments and exit the program with status codes
import sys
# Import Path for clean, cross-platform file path handling
from pathlib import Path
# Import Lexer to break raw source code into a stream of tokens
from .lexer import Lexer
# Import Parser to build an Abstract Syntax Tree (AST) from the tokens
from .parser import Parser
# Import Interpreter to execute the generated AST
from .interpreter import Interpreter
# Import the base KernError exception to catch all language-specific errors
from .errors import KernError

# SOME FUNCTIONS ARE NOT EXPLAINED #

# Run function
# Read, lex, parse, and execute a Kern source file at the given path
def run_file(filepath: str) -> None:
    # Convert the input string into an absolute, resolved file path
    path = Path(filepath).resolve()
    # Verify that the target file actually exists on disk
    if not path.exists():
        print(f"Error: file '{filepath}' not found.")
        sys.exit(1)
    # Warn the user if the file does not use the standard '.krn' extension
    if path.suffix != ".krn":
        print(f"Warning: It is recommended to use the '.krn' extension (got '{path.suffix}').")

    # Read the entire source file content using UTF-8 encoding
    code = path.read_text(encoding="utf-8")

    try:
        # Step 1: Initialize the lexer and convert source text into tokens
        lexer = Lexer(code)
        tokens = lexer.tokenize()

        # Step 2: Initialize the parser and build the Abstract Syntax Tree (AST)
        parser = Parser(tokens)
        ast = parser.parse()

        # Step 3: Initialize the interpreter (passing the file's directory for relative imports) and run the AST
        interpreter = Interpreter(base_dir=path.parent)
        interpreter.run(ast)
    # Catch any syntax, type, or runtime errors raised by Kern and exit cleanly
    except KernError as e:
        print(f"Kern error: ({path.name}): {e}")
        sys.exit(1)

# Entry point for the command-line interface (CLI)
def main() -> None:
    # Ensure a file path argument was passed via the command line
    if len(sys.argv) < 2:
        print("Usage: kern <файл.krn>")
        sys.exit(1)
    # Execute the specified Kern file
    run_file(sys.argv[1])

# Run the main entry point only when this script is executed directly
if __name__ == "__main__":
    main()
