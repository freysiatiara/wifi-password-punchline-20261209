#!/usr/bin/env python3
"""Write the Wi-Fi Password Punchline Sprint entry."""

import os

ENTRY = (
    "Our guest Wi-Fi password has survived three routers, "
    "two moves, and one ex who still parks outside."
)


def output_path():
    explicit = os.environ.get("ENTRY_OUTPUT")
    if explicit:
        return explicit
    for name in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        directory = os.environ.get(name)
        if directory:
            return os.path.join(directory, "entry.txt")
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main():
    if not ENTRY.strip() or not 1 <= len(ENTRY) <= 140:
        raise ValueError("entry must be 1-140 non-whitespace characters")
    path = output_path()
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
