import random

from brain_games.games.gcd import gcd, gcd_game
from brain_games.scripts.brain_gcd import main


def test_gcd():
    assert gcd(25, 50) == 25
    assert gcd(100, 52) == 4
    assert gcd(3, 9) == 3
    assert gcd(1, 1) == 1
    assert gcd(7, 13) == 1
    assert gcd(10, 10) == 10
    assert gcd(12, 8) == 4
    assert gcd(48, 36) == 12
    assert gcd(99, 33) == 33
    assert gcd(100, 100) == 100
    assert gcd(5, 0) == 5
    assert gcd(0, 5) == 5


def test_gcd_game(monkeypatch):
    ints = iter([25, 50])
    monkeypatch.setattr(random, "randint", lambda a, b: next(ints))
    assert gcd_game() == ("25 50", "25")


def test_main_win_byte_exact(monkeypatch, fake_input, capsys):
    ints = iter([25, 50, 100, 52, 3, 9])
    monkeypatch.setattr(random, "randint", lambda a, b: next(ints))
    monkeypatch.setattr(
        "builtins.input", fake_input(["Sam", "25", "4", "3"])
    )
    main()
    out = capsys.readouterr().out
    assert out == (
        "Welcome to the Brain Games!\n"
        "May I have your name? Hello, Sam!\n"
        "Find the greatest common divisor of given numbers.\n"
        "Question: 25 50\n"
        "Your answer: Correct!\n"
        "Question: 100 52\n"
        "Your answer: Correct!\n"
        "Question: 3 9\n"
        "Your answer: Correct!\n"
        "Congratulations, Sam!\n"
    )
