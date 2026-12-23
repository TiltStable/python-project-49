import random

import pytest

from brain_games.games.calc import calc_game
from brain_games.scripts.brain_calc import main


def test_calc_game_addition(monkeypatch):
    ints = iter([12, 30])
    ops = iter(["+"])
    monkeypatch.setattr(random, "randint", lambda a, b: next(ints))
    monkeypatch.setattr(random, "choice", lambda seq: next(ops))
    assert calc_game() == ("12 + 30", "42")


def test_calc_game_subtraction_negative_result(monkeypatch):
    ints = iter([3, 10])
    ops = iter(["-"])
    monkeypatch.setattr(random, "randint", lambda a, b: next(ints))
    monkeypatch.setattr(random, "choice", lambda seq: next(ops))
    assert calc_game() == ("3 - 10", "-7")


def test_calc_game_multiplication(monkeypatch):
    ints = iter([7, 8])
    ops = iter(["*"])
    monkeypatch.setattr(random, "randint", lambda a, b: next(ints))
    monkeypatch.setattr(random, "choice", lambda seq: next(ops))
    assert calc_game() == ("7 * 8", "56")


def test_calc_game_unknown_operation_raises(monkeypatch):
    ints = iter([1, 1])
    ops = iter(["?"])
    monkeypatch.setattr(random, "randint", lambda a, b: next(ints))
    monkeypatch.setattr(random, "choice", lambda seq: next(ops))
    with pytest.raises(ValueError, match="Unknown operation"):
        calc_game()


def test_main_win_byte_exact(monkeypatch, fake_input, capsys):
    ints = iter([12, 30, 3, 10, 7, 8])
    ops = iter(["+", "-", "*"])
    monkeypatch.setattr(random, "randint", lambda a, b: next(ints))
    monkeypatch.setattr(random, "choice", lambda seq: next(ops))
    monkeypatch.setattr(
        "builtins.input", fake_input(["Sam", "42", "-7", "56"])
    )
    main()
    out = capsys.readouterr().out
    assert out == (
        "Welcome to the Brain Games!\n"
        "May I have your name? Hello, Sam!\n"
        "What is the result of the expression?\n"
        "Question: 12 + 30\n"
        "Your answer: Correct!\n"
        "Question: 3 - 10\n"
        "Your answer: Correct!\n"
        "Question: 7 * 8\n"
        "Your answer: Correct!\n"
        "Congratulations, Sam!\n"
    )
