from brain_games.engine import run_game
from brain_games.games.progression import progression_game

TASK = "What number is missing in the progression?"


def main() -> None:
    run_game(progression_game, TASK)


if __name__ == "__main__":
    main()
