import random

from brain_games.games.progression import build_progression, progression_game
from brain_games.scripts.brain_progression import main


def test_build_progression():
    assert build_progression(5, 2) == [5, 7, 9, 11, 13, 15, 17, 19, 21, 23]
    assert build_progression(14, 5) == [
        14, 19, 24, 29, 34, 39, 44, 49, 54, 59,
    ]
    assert build_progression(2, 3) == [2, 5, 8, 11, 14, 17, 20, 23, 26, 29]


def test_progression_game_hidden_in_middle(monkeypatch):
    ints = iter([5, 2, 5])
    monkeypatch.setattr(random, "randint", lambda a, b: next(ints))
    assert progression_game() == ("5 7 9 11 13 .. 17 19 21 23", "15")


def test_progression_game_hidden_at_start(monkeypatch):
    ints = iter([2, 3, 0])
    monkeypatch.setattr(random, "randint", lambda a, b: next(ints))
    assert progression_game() == (".. 5 8 11 14 17 20 23 26 29", "2")


def test_progression_game_hidden_at_end(monkeypatch):
    ints = iter([14, 5, 9])
    monkeypatch.setattr(random, "randint", lambda a, b: next(ints))
    assert progression_game() == ("14 19 24 29 34 39 44 49 54 ..", "59")


def test_main_win_byte_exact(monkeypatch, fake_input, capsys):
    ints = iter([5, 2, 5, 2, 3, 3, 14, 5, 9])
    monkeypatch.setattr(random, "randint", lambda a, b: next(ints))
    monkeypatch.setattr(
        "builtins.input", fake_input(["Sam", "15", "11", "59"])
    )
    main()
    out = capsys.readouterr().out
    assert out == (
        "Welcome to the Brain Games!\n"
        "May I have your name? Hello, Sam!\n"
        "What number is missing in the progression?\n"
        "Question: 5 7 9 11 13 .. 17 19 21 23\n"
        "Your answer: Correct!\n"
        "Question: 2 5 8 .. 14 17 20 23 26 29\n"
        "Your answer: Correct!\n"
        "Question: 14 19 24 29 34 39 44 49 54 ..\n"
        "Your answer: Correct!\n"
        "Congratulations, Sam!\n"
    )
