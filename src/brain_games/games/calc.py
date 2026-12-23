import random

MIN_NUMBER = 1
MAX_NUMBER = 100
OPERATIONS = ("+", "-", "*")


def calc_game() -> tuple[str, str]:
    a = random.randint(MIN_NUMBER, MAX_NUMBER)
    b = random.randint(MIN_NUMBER, MAX_NUMBER)
    operation = random.choice(OPERATIONS)
    match operation:
        case "+":
            result = a + b
        case "-":
            result = a - b
        case "*":
            result = a * b
        case _:
            raise ValueError(f"Unknown operation: {operation}")
    return f"{a} {operation} {b}", str(result)
