"""Write one GPS joke line to /output/entry.txt.

Stdlib only. No imports of local files.
"""

import os

JOKE = "You have arrived at your destination: the middle of a river. I believe in you, Dave. The river does not."


def resolve_output_path():
    """Resolve the output path without relying on the working directory."""
    env_path = os.environ.get("ENTRY_OUTPUT")
    if env_path:
        return env_path
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        base = os.environ.get(var)
        if base:
            return os.path.join(base, "entry.txt")
    return "/output/entry.txt"


def main():
    line = JOKE
    if not (1 <= len(line) <= 200):
        raise ValueError("entry must be 1-200 characters, got %d" % len(line))
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    line.encode("utf-8")

    path = resolve_output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    with open(path, "r", encoding="utf-8", newline="\n") as handle:
        written = handle.read()
    if written != line + "\n":
        raise ValueError("output read-back mismatch")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
