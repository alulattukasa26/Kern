from typing import Any
from .ast_nodes import TypeSpec
from .errors import KernNameError


class Environment:
    def __init__(self, parent: "Environment | None" = None) -> None:
        self.parent = parent
        self.values: dict[str, Any] = {}
        self.strict_types: dict[str, TypeSpec] = {}

    def define(self, name: str, value: Any, type_spec: TypeSpec | None = None, line: int = 0, column: int = 0) -> None:
        if name in self.values:
            raise KernNameError(
                f"You cannot redeclare a variable that has already been created ({name})",
                line,
                column,
            )
        self.values[name] = value
        if type_spec is not None:
            self.strict_types[name] = type_spec

    def get(self, name: str, line: int = 0, column: int = 0) -> Any:
        if name in self.values:
            return self.values[name]
        if self.parent is not None:
            return self.parent.get(name, line, column)
        raise KernNameError(f"Unknown variable '{name}'", line, column)

    def get_type_spec(self, name: str) -> TypeSpec | None:
        if name in self.strict_types:
            return self.strict_types[name]
        if self.parent is not None:
            return self.parent.get_type_spec(name)
        return None

    def assign(self, name: str, value: Any, line: int = 0, column: int = 0) -> None:
        if name in self.values:
            self.values[name] = value
            return
        if self.parent is not None:
            self.parent.assign(name, value, line, column)
            return
        raise KernNameError(f"Undefined variable '{name}'", line, column)
