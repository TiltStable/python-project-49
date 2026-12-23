import random

import prompt

from brain_games.cli import welcome_user

ROUNDS_COUNT = 3
MIN_NUMBER = 1
MAX_NUMBER = 100


def is_even(number: int) -> bool:
    return number % 2 == 0


def main() -> None:
    print("Welcome to the Brain Games!")
    name = welcome_user()
    print('Answer "yes" if the number is even, otherwise answer "no".')
    for _ in range(ROUNDS_COUNT):
        number = random.randint(MIN_NUMBER, MAX_NUMBER)
        correct_answer = "yes" if is_even(number) else "no"
        print(f"Question: {number}")
        answer = prompt.string("Your answer: ")
        if answer != correct_answer:
            print(
                f"'{answer}' is the wrong answer ;(. "
                f"The correct answer was '{correct_answer}'."
            )
            print(f"Let's try again, {name}!")
            return
        print("Correct!")
    print(f"Congratulations, {name}!")


if __name__ == "__main__":
    main()
