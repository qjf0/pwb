#!/usr/bin/env python3
from pathlib import Path

archive_path = "./archive"

archive = Path(archive_path)

section_register = [
    (d.name, f"{d.name}/")
    for d in sorted(archive.iterdir())
    if d.is_dir()
]

def main():
    for i in section_register:
        print(i[0], i[1])

main()
