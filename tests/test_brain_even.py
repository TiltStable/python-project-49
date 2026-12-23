import random

from brain_games.cli import welcome_user
from brain_games.scripts.brain_even import is_even, main


def test_is_even():
    assert is_even(6) is True
    assert is_even(100) is True
    assert is_even(0) is True
    assert is_even(15) is False
    assert is_even(7) is False
    assert is_even(1) is False


def test_welcome_user_returns_name(monkeypatch, fake_input):
    monkeypatch.setattr("builtins.input", fake_input(["Bill"]))
    assert welcome_user() == "Bill"


def test_main_win(monkeypatch, fake_input, capsys):
    numbers = iter([15, 6, 7])
    monkeypatch.setattr(random, "randint", lambda a, b: next(numbers))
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


def test_main_wrong_answer(monkeypatch, fake_input, capsys):
    numbers = iter([15])
    monkeypatch.setattr(random, "randint", lambda a, b: next(numbers))
    monkeypatch.setattr("builtins.input", fake_input(["Bill", "yes"]))
    main()
    out = capsys.readouterr().out
    assert out.endswith(
        "'yes' is the wrong answer ;(. The correct answer was 'no'.\n"
        "Let's try again, Bill!\n"
    )
    assert "Congratulations" not in out


def test_main_invalid_input_is_wrong(monkeypatch, fake_input, capsys):
    numbers = iter([6])
    monkeypatch.setattr(random, "randint", lambda a, b: next(numbers))
    monkeypatch.setattr("builtins.input", fake_input(["Sam", "n"]))
    main()
    out = capsys.readouterr().out
    assert out.endswith(
        "'n' is the wrong answer ;(. The correct answer was 'yes'.\n"
        "Let's try again, Sam!\n"
    )
