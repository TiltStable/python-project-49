import random

PROGRESSION_LENGTH = 10
MIN_START = 1
MAX_START = 100
MIN_STEP = 1
MAX_STEP = 10


def build_progression(start: int, step: int) -> list[int]:
    return [start + index * step for index in range(PROGRESSION_LENGTH)]


def progression_game() -> tuple[str, str]:
    start = random.randint(MIN_START, MAX_START)
    step = random.randint(MIN_STEP, MAX_STEP)
    hidden_index = random.randint(0, PROGRESSION_LENGTH - 1)
    progression = build_progression(start, step)
    correct_answer = str(progression[hidden_index])
    question = " ".join(
        ".." if index == hidden_index else str(number)
        for index, number in enumerate(progression)
    )
    return question, correct_answer
