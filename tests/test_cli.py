from mateng.cli import greet


def test_greet() -> None:
    assert greet("Codex") == "Hello, Codex!"
