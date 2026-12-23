import subprocess
import sys

from brain_games.scripts.brain_games import main


def test_main_prints_welcome(capsys):
    main()
    assert capsys.readouterr().out == "Welcome to the Brain Games!\n"


def test_import_prints_nothing():
    result = subprocess.run(
        [sys.executable, "-c", "import brain_games.scripts.brain_games"],
        capture_output=True,
        text=True,
        check=True,
    )
    assert result.stdout == ""
