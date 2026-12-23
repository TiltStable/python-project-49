from brain_games.engine import run_game
from brain_games.games.prime import prime_game

TASK = 'Answer "yes" if given number is prime. Otherwise answer "no".'


def main() -> None:
    run_game(prime_game, TASK)


if __name__ == "__main__":
    main()
