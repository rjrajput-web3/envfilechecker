#!/usr/bin/env python3
"""Check a .env file for common mistakes without ever printing values.

Finds duplicate keys, empty values, invalid key names, unquoted values
containing spaces, and lines that are not KEY=value at all. Values are
never echoed, so it is safe to run in CI logs.
"""
import re
import sys

KEY_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")


def check(path):
    problems = []
    seen = {}
    try:
        with open(path, encoding="utf-8") as fh:
            lines = fh.readlines()
    except OSError as exc:
        print(f"error: cannot read {path}: {exc.strerror}")
        return 2
    for lineno, raw in enumerate(lines, 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("export "):
            line = line[len("export "):].lstrip()
        if "=" not in line:
            problems.append(f"line {lineno}: not KEY=value")
            continue
        key, _, value = line.partition("=")
        key = key.strip()
        value = value.strip()
        if not KEY_RE.match(key):
            problems.append(f"line {lineno}: invalid key name {key!r}")
            continue
        if key in seen:
            problems.append(
                f"line {lineno}: duplicate key {key} (first on line {seen[key]})"
            )
        else:
            seen[key] = lineno
        if value == "":
            problems.append(f"line {lineno}: {key} has an empty value")
        elif value[0] in "\"'" and value[-1] != value[0]:
            problems.append(f"line {lineno}: {key} has an unclosed quote")
        elif value[0] not in "\"'" and any(c.isspace() for c in value):
            problems.append(
                f"line {lineno}: {key} value contains spaces but is not quoted"
            )
    if problems:
        for problem in problems:
            print(problem)
        print(f"{len(problems)} problem(s) in {path}")
        return 1
    print(f"OK: {path} ({len(seen)} keys, no problems)")
    return 0


def main(argv):
    if len(argv) < 2:
        print("usage: envfilechecker.py FILE [FILE ...]")
        return 2
    worst = 0
    for path in argv[1:]:
        worst = max(worst, check(path))
    return worst


if __name__ == "__main__":
    sys.exit(main(sys.argv))
