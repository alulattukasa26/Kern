### IMPORTS ###
# Import Any to indicate that a variable can store any data type
from typing import Any
# Import TypeSpec to handle strict type annotations in the language
from .ast_nodes import TypeSpec
# Import custom exceptions for variable naming and runtime errors
from .errors import KernNameError, KernRuntimeError

# SOME FUNCTIONS ARE NOT EXPLAINED #

# Class Environment manages variable scopes (storing variables, types, and constants)
class Environment:
    # Initialize the scope; parent holds a reference to the enclosing (outer) scope
    def __init__(self, parent: "Environment | None" = None) -> None:
        # Store the reference to the parent scope (if one exists)
        self.parent = parent
        # Dictionary mapping variable names to their current values
        self.values: dict[str, Any] = {}
        # Dictionary storing strict type constraints for typed variables
        self.strict_types: dict[str, TypeSpec] = {}
        # Set of variable names declared as constants (cannot be reassigned)
        self.constants: set[str] = set()

    # Declare a new variable or constant in the current scope
    def define(self, name: str, value: Any, type_spec: TypeSpec | None = None, line: int = 0, column: int = 0, is_const: bool = False) -> None:
        # Check if a variable with this name already exists in the current scope
        if name in self.values:
            # Raise a name error with source location if the variable is already declared
            raise KernNameError(
                f"You cannot redeclare a variable that has already been created ({name})",
                line,
                column,
            )
        # If marked as a constant, record its name in the constants set
        if is_const:
            self.constants.add(name)
        # Store the variable's value in the values dictionary
        self.values[name] = value
        # If a strict type is specified, save it in the strict_types dictionary
        if type_spec is not None:
            self.strict_types[name] = type_spec

    # Retrieve the value of a variable by its name
    def get(self, name: str, line: int = 0, column: int = 0) -> Any:
        # First, look up the variable in the current (local) scope
        if name in self.values:
            return self.values[name]
        # If not found locally, recursively search in the parent scope
        if self.parent is not None:
            return self.parent.get(name, line, column)
        # Raise an error if the variable does not exist anywhere in the scope chain
        raise KernNameError(f"Unknown variable '{name}'", line, column)

    # Retrieve the strict type specification for a variable (if defined)
    def get_type_spec(self, name: str) -> TypeSpec | None:
        # Check if a type constraint is stored for this variable in the current scope
        if name in self.strict_types:
            return self.strict_types[name]
        # If not found locally, check the parent scope recursively
        if self.parent is not None:
            return self.parent.get_type_spec(name)
        # Return None if no strict type was specified for this variable
        return None

    # Assign a new value to an already declared variable
    def assign(self, name: str, value: Any, line: int = 0, column: int = 0) -> None:
        # Prevent modification if the variable is declared as a constant in this scope
        if name in self.constants:
            raise KernRuntimeError(f"Cannot reassign constant '{name}'", line, column)
        # If the variable exists in the current scope, update its value and return
        if name in self.values:
            self.values[name] = value
            return
        # If not found locally, delegate the assignment to the parent scope
        if self.parent is not None:
            self.parent.assign(name, value, line, column)
            return
        # Raise an error if the variable was never declared in any scope
        raise KernNameError(f"Undefined variable '{name}'", line, column)
