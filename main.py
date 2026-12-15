#!/usr/bin/env python3
from dataclasses import dataclass
from typing import Callable
from pathlib import Path
import html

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
        name="section0:article.md",
        title="article 0",
        date="2026-12-12-13:12",
        handler=temporary_handler,
    ),
    Entity(
        name="section1:sub-section:article.md",
        title="article 1",
        date="2026-12-12-13:13",
        handler=temporary_handler,
    ),
]


def extract_sections() -> list[str]:
    """Extract all unique first-segment sections, preserving order."""
    return list(dict.fromkeys(e.name.split(":")[0] for e in file_register))


def replace_slot(template: str, slot: str, value: str) -> str:
    return template.replace("{{{" + slot + "}}}", value)


def load_templates() -> dict[str, str]:
    return {
        name: Path(path).read_text(encoding="utf-8")
        for name, path in template_register.items()
    }


def make_a_tag(href: str, string: str) -> str:
    return f'<a href="{html.escape(href, quote=True)}">{html.escape(string)}</a>'

def build_homepage(templates: dict[str, str], sections: list[str]) -> str:
    template = templates["homepage"]
    template = replace_slot(template, "page_title", config["homepage"]["title"])
    template = replace_slot(template, "user_name", config["name"])

    nav = ""
    for string in sections:
        nav += make_a_tag(f"./{string}.html", string)

    template = replace_slot(template, "sections", nav)
    return template

def main() -> int:
    sections = extract_sections()
    templates = load_templates()


    print(build_homepage(templates, sections))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
