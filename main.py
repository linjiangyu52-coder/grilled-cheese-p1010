#!/usr/bin/env python3
"""One-Line Recipe for the Perfect Grilled Cheese Sandwich.

A make.fun entry: the whole output is one cookable recipe line,
written to /output/entry.txt. The trick is dry-toasting the inner
faces first, so the crumb never steams itself soggy under the cheese,
while mayonnaise on the outsides crisps edge to edge.
"""

import os

TITLE = "Dry-Toast the Inside First"

LINE = (
    "Dry-toast the inner faces of 1.5cm sourdough 30s, mayo the "
    "outsides edge-to-edge, fill with 50g grated Gruyère + 30g sharp "
    "cheddar, cover on low 4 min, flip 3, rest 1 on a rack."
)

# The judge brief asks for concrete bread, cheese, crust fat, low-and-
# slow timing and one memorable trick; keep every one of them present.
REQUIRED = ("sourdough", "Gruyère", "cheddar", "mayo", "low", "4 min")


def check(line):
    assert "\n" not in line, "recipe must be one line"
    assert 1 <= len(line) <= 200, f"gate is 1-200 chars, got {len(line)}"
    assert line == line.strip() and line.endswith(".")
    for word in REQUIRED:
        assert word in line, f"missing concrete detail: {word}"
    return line


def main():
    line = check(LINE)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(f"{TITLE}: wrote {len(line)} characters to {path}")
    print(line)


if __name__ == "__main__":
    main()
