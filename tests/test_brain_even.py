import random

from brain_games.games.even import even_game, is_even
from brain_games.scripts.brain_even import main


def test_is_even():
    assert is_even(6) is True
    assert is_even(100) is True
    assert is_even(0) is True
    assert is_even(15) is False
    assert is_even(7) is False
    assert is_even(1) is False


def test_even_game(monkeypatch):
    ints = iter([15])
    monkeypatch.setattr(random, "randint", lambda a, b: next(ints))
    assert even_game() == ("15", "no")


def test_main_win_byte_exact(monkeypatch, fake_input, capsys):
    ints = iter([15, 6, 7])
    monkeypatch.setattr(random, "randint", lambda a, b: next(ints))
    monkeypatch.setattr(
        "builtins.input", fake_input(["Bill", "no", "yes", "no"])
    )
    main()
    out = capsys.readouterr().out
    assert out == (
        "Welcome to the Brain Games!\n"
        "May I have your name? Hello, Bill!\n"
        'Answer "yes" if the number is even, otherwise answer "no".\n'
        "Question: 15\n"
        "Your answer: Correct!\n"
        "Question: 6\n"
        "Your answer: Correct!\n"
        "Question: 7\n"
        "Your answer: Correct!\n"
        "Congratulations, Bill!\n"
    )
