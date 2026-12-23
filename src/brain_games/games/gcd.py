import random

MIN_NUMBER = 1
MAX_NUMBER = 100


def gcd(a: int, b: int) -> int:
    while b:
        a, b = b, a % b
    return a


def gcd_game() -> tuple[str, str]:
    a = random.randint(MIN_NUMBER, MAX_NUMBER)
    b = random.randint(MIN_NUMBER, MAX_NUMBER)
    return f"{a} {b}", str(gcd(a, b))
