#!/usr/bin/env python3
from dataclasses import dataclass
from tempfile import template
from typing import Callable
from pathlib import Path

def temporary_handler():
    print("this is just a temporary handler")

@dataclass
class Entity:
    name: str
    title: str
    handler: Callable[[], None]
    date: str = ""

# Global Configuration
config = {
    "name": "this is the user name",

    "homepage": {
        "title": "this is the title of home page",
    },

    "input_dir_path": "./archive",
    "output_dir_path": "./output",
}

template_register = {
    "homepage": "./template/index.html",
}

file_register = [
    Entity(
        name = "section0:article.md",
        title = "article 0",
        date = "2026-12-12-13:12",

        handler = temporary_handler,
    ),

    Entity(
        name = "section1:sub-section:article.md",
        title = "article 1",
        date = "2026-12-12-13:13",

        handler = temporary_handler,
    ),
]

# Extract all the first sections in the file_register
def extract_sections() -> list:
    sections = []
    for entity in file_register:
        section = entity.name.split(":")[0]
        if section not in sections:
            sections.append(section)

    return sections

def replace_slot(template: str, slots: str, string: str) -> str:
    return template.replace("{{{" + slots + "}}}", string)

def load_templates() -> dict[str, str]:
    return {
        name: Path(path).read_text(encoding="utf-8")
        for name, path in template_register.items()
    }

def main() -> int:
    sections = extract_sections()
    templates = load_templates()
    for section in sections:
        print(section)

    print(templates["homepage"])
    return 1

if __name__ == "__main__":
    raise SystemExit(main())
