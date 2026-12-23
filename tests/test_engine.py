from brain_games.engine import run_game


def make_stub_game(questions):
    iterator = iter(questions)
    calls = []

    def game():
        calls.append(True)
        return next(iterator)

    return game, calls


def test_run_game_win_exact_output(monkeypatch, fake_input, capsys):
    game, calls = make_stub_game(
        [("2 + 2", "4"), ("3 * 3", "9"), ("10 - 4", "6")]
    )
    monkeypatch.setattr("builtins.input", fake_input(["Bill", "4", "9", "6"]))
    run_game(game, "Test task.")
    out = capsys.readouterr().out
    assert out == (
        "Welcome to the Brain Games!\n"
        "May I have your name? Hello, Bill!\n"
        "Test task.\n"
        "Question: 2 + 2\n"
        "Your answer: Correct!\n"
        "Question: 3 * 3\n"
        "Your answer: Correct!\n"
        "Question: 10 - 4\n"
        "Your answer: Correct!\n"
        "Congratulations, Bill!\n"
    )
    assert len(calls) == 3


def test_run_game_wrong_answer(monkeypatch, fake_input, capsys):
    game, calls = make_stub_game([("5 - 10", "-7")])
    monkeypatch.setattr("builtins.input", fake_input(["Bill", "5"]))
    run_game(game, "Test task.")
    out = capsys.readouterr().out
    assert out.endswith(
        "'5' is the wrong answer ;(. The correct answer was '-7'.\n"
        "Let's try again, Bill!\n"
    )
    assert "Congratulations" not in out
    assert len(calls) == 1


def test_run_game_invalid_input_is_wrong(monkeypatch, fake_input, capsys):
    game, _ = make_stub_game([("4", "yes")])
    monkeypatch.setattr("builtins.input", fake_input(["Sam", "n"]))
    run_game(game, "Test task.")
    out = capsys.readouterr().out
    assert out.endswith(
        "'n' is the wrong answer ;(. The correct answer was 'yes'.\n"
        "Let's try again, Sam!\n"
    )
