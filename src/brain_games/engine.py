from collections.abc import Callable

import prompt

from brain_games.cli import welcome_user

ROUNDS_COUNT = 3


def run_game(game: Callable[[], tuple[str, str]], task: str) -> None:
    print("Welcome to the Brain Games!")
    name = welcome_user()
    print(task)
    for _ in range(ROUNDS_COUNT):
        question, correct_answer = game()
        print(f"Question: {question}")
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
