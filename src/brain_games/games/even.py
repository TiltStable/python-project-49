import random

MIN_NUMBER = 1
MAX_NUMBER = 100


def is_even(number: int) -> bool:
    return number % 2 == 0


def even_game() -> tuple[str, str]:
    number = random.randint(MIN_NUMBER, MAX_NUMBER)
    return str(number), "yes" if is_even(number) else "no"
