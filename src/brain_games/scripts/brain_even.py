from brain_games.engine import run_game
from brain_games.games.even import even_game

TASK = 'Answer "yes" if the number is even, otherwise answer "no".'


def main() -> None:
    run_game(even_game, TASK)


if __name__ == "__main__":
    main()
