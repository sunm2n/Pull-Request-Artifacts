"""Tiny greeting helper used to try out the pull request flow."""
import sys


def greet(name: str = "world") -> str:
    name = name.strip() or "world"
    return f"Hello, {name}!"


if __name__ == "__main__":
    print(greet(" ".join(sys.argv[1:])))
