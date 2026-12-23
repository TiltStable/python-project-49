import subprocess
import sys

from brain_games.cli import welcome_user
from brain_games.scripts.brain_games import main


def fake_input(answers):
    """Emulate builtins.input: it prints the prompt, then returns a line."""
    iterator = iter(answers)

    def input_(prompt=""):
        print(prompt, end="")
        return next(iterator)

    return input_


def test_welcome_user_greets_by_name(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", fake_input(["John"]))
    welcome_user()
    assert capsys.readouterr().out == "May I have your name? Hello, John!\n"


def test_welcome_user_repeats_on_empty_input(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", fake_input(["", "John"]))
    welcome_user()
    out = capsys.readouterr().out
    assert out.count("May I have your name? ") == 2
    assert out.endswith("Hello, John!\n")


def test_main_prints_welcome_and_greets_user(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", fake_input(["John"]))
    main()
    out = capsys.readouterr().out
    assert out == (
        "Welcome to the Brain Games!\n"
        "May I have your name? Hello, John!\n"
    )


def test_import_prints_nothing():
    result = subprocess.run(
        [sys.executable, "-c", "import brain_games.scripts.brain_games"],
        capture_output=True,
        text=True,
        check=True,
    )
    assert result.stdout == ""
