# MAIN KERN-ERROR CLASS
class KernError(Exception):
    def __init__(self, message: str, line: int | None = None, column: int | None = None):
        self.line = line
        self.column = column
        self.message = message
        super().__init__(message)
    def __str__(self) -> str:
        if self.line is not None and self.column is not None:
            return f"[Line: {self.line}, Col: {self.column}]: {self.message}"
        return self.message

# SUBCLASSES
class KernSyntaxError(KernError):
    pass
class KernTypeError(KernError):
    pass
class KernNameError(KernError):
    pass
class KernRuntimeError(KernError):
    pass