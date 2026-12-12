#!/usr/bin/env python3
from dataclasses import dataclass
from typing import Callable

def test_handler() -> None:
    print("this is a test handler")

@dataclass
class Entity:
    path: str
    title: str
    handler: Callable[[], None]
    date: str = " "
    pinned: bool = False

# Website data registry
# A parser and an output handler need to be specified manually for each page
user_name = "user"
user_root = "./archive"

user_register = [
    Entity(
        path="tab0/article.md",
        title="Article 0",
        handler=test_handler,
        date="2026-12-12-13:12",
        pinned=True,
    ),
    Entity(
        path="tab1/subtab0/article.md",
        title="Article 1",
        handler=test_handler,
        date="2026-12-12-13:13",
    ),
]


def main() -> int:
    for entity in user_register:
        print(f"[{entity.title}] {entity.path} (pinned={entity.pinned})")
        entity.handler()
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
