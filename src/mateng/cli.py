"""Command line interface for mateng."""

from __future__ import annotations

import argparse


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="mateng", description="Run the mateng CLI.")
    parser.add_argument("--name", default="world", help="Name to greet.")
    return parser


def greet(name: str) -> str:
    return f"Hello, {name}!"


def main() -> None:
    args = build_parser().parse_args()
    print(greet(args.name))
