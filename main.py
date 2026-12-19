#!/usr/bin/env python3
"""Write the fridge entry line to the output file."""

import os
import sys

ENTRY = "Fourth opening, 2:15 AM: he brought a spoon for one taste and a second spoon for the sequel."


def validate(text):
    if not isinstance(text, str) or text == "":
        raise ValueError("entry must be a non-empty string")
    if len(text) > 180:
        raise ValueError("entry must be at most 180 characters")
    if any(ch in text for ch in ("\n", "\r", "\t")):
        raise ValueError("entry must be a single line without tabs")
    if text[0].isspace() or text[-1].isspace():
        raise ValueError("entry must not have leading or trailing whitespace")
    return text


def choose_path():
    primary = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        probe = "/output/.write_probe"
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("")
        os.remove(probe)
        return primary
    except OSError:
        return os.path.join(os.getcwd(), "entry.txt")


def write_entry(target, text):
    parent = os.path.dirname(os.path.abspath(target))
    os.makedirs(parent, exist_ok=True)
    payload = text.encode("utf-8")
    with open(target, "wb") as handle:
        handle.write(payload)


def main():
    text = validate(ENTRY)
    target = choose_path()
    try:
        write_entry(target, text)
    except OSError:
        if os.path.abspath(target) == os.path.abspath(os.path.join(os.getcwd(), "entry.txt")):
            raise
        write_entry(os.path.join(os.getcwd(), "entry.txt"), text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
