"""Safe counterpart used for contrast in the DevSLM security scan."""


def add(a, b):
    """Return a + b, rejecting booleans and non-numeric operands."""
    for value in (a, b):
        # bool is a subclass of int, but True + 1 is almost certainly a bug.
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError(f"add() requires numbers, got {type(value).__name__}")
    return a + b


def greet(name):
    """Return a greeting for *name* (surrounding whitespace is stripped)."""
    if not isinstance(name, str):
        raise TypeError(f"greet() requires a string, got {type(name).__name__}")
    cleaned = " ".join(name.split())
    if not cleaned:
        raise ValueError("greet() requires a non-empty name")
    return f"Hello, {cleaned}"
