from brain_games.engine import run_game
from brain_games.games.calc import calc_game

TASK = "What is the result of the expression?"


def main() -> None:
    run_game(calc_game, TASK)


if __name__ == "__main__":
    main()
