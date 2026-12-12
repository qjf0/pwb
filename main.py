#!/usr/bin/env python3
from dataclasses import dataclass
from pathlib import Path
from typing import Callable
import html as html_mod
import re


def esc(s: str) -> str:
    return html_mod.escape(str(s))


def test_handler() -> None:
    print("this is a test handler")


@dataclass
class Entity:
    path: str
    title: str
    handler: Callable[[], None]
    date: str = " "
    pinned: bool = False


# Configuration
site_config = {
    "user_name": "user",
    "homepage_title": "homepage_title",
    "input": "./archive",
    "output": "./output",
}

template_register = {
    "homepage": "./template/index.html",
}

file_register = [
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


def render(template: str, **slots: str) -> str:
    for key, value in slots.items():
        template = template.replace("{{{" + key + "}}}", str(value))
    left = re.findall(r"\{\{\{\w+\}\}\}", template)
    if left:
        raise ValueError(f"unfilled placeholders: {left}")
    return template


def collect_tabs(register: list[Entity]) -> list[str]:
    tabs = {
        Path(e.path).parts[0]
        for e in register
        if Path(e.path).parts
    }
    return sorted(tabs)


def build_nav(tabs: list[str], root: str = "./") -> str:
    return "".join(
        f'<a href="{root}{esc(tab)}/">{esc(tab)}</a>'
        for tab in tabs
    )


def generate_homepage() -> Path:
    tpl_path = Path(template_register["homepage"])
    tpl = tpl_path.read_text(encoding="utf-8")

    nav_html = build_nav(collect_tabs(file_register))

    html = render(
        tpl,
        page_title=esc(site_config["homepage_title"]),
        user_name=esc(site_config["user_name"]),
        nav=nav_html,
    )

    out = Path(site_config["output"]) / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    return out


def main() -> int:
    out = generate_homepage()
    print(f"wrote {out}")

    for entity in file_register:
        print(f"[{entity.title}] {entity.path} (pinned={entity.pinned})")
        entity.handler()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
