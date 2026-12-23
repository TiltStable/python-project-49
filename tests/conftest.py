import pytest


@pytest.fixture
def fake_input():
    """Return a factory: fake_input(["John", ...]) -> builtins.input mock.

    Emulates the builtins.input contract: prints the prompt, then returns
    the next canned answer.
    """
    def factory(answers):
        iterator = iter(answers)

        def input_(prompt=""):
            print(prompt, end="")
            return next(iterator)

        return input_

    return factory
