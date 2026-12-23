import random

from brain_games.games.prime import is_prime, prime_game
from brain_games.scripts.brain_prime import main


def test_is_prime():
    assert is_prime(0) is False
    assert is_prime(1) is False
    assert is_prime(2) is True
    assert is_prime(3) is True
    assert is_prime(4) is False
    assert is_prime(5) is True
    assert is_prime(9) is False
    assert is_prime(13) is True
    assert is_prime(15) is False
    assert is_prime(49) is False
    assert is_prime(97) is True
    assert is_prime(100) is False


def test_prime_game(monkeypatch):
    ints = iter([7])
    monkeypatch.setattr(random, "randint", lambda a, b: next(ints))
    assert prime_game() == ("7", "yes")

    ints = iter([49])
    monkeypatch.setattr(random, "randint", lambda a, b: next(ints))
    assert prime_game() == ("49", "no")


def test_main_win_byte_exact(monkeypatch, fake_input, capsys):
    ints = iter([7, 49, 97])
    monkeypatch.setattr(random, "randint", lambda a, b: next(ints))
    monkeypatch.setattr(
        "builtins.input", fake_input(["Sam", "yes", "no", "yes"])
    )
    main()
    out = capsys.readouterr().out
    assert out == (
        "Welcome to the Brain Games!\n"
        "May I have your name? Hello, Sam!\n"
        'Answer "yes" if given number is prime. Otherwise answer "no".\n'
        "Question: 7\n"
        "Your answer: Correct!\n"
        "Question: 49\n"
        "Your answer: Correct!\n"
        "Question: 97\n"
        "Your answer: Correct!\n"
        "Congratulations, Sam!\n"
    )
