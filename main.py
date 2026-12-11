"""It Works on My Machine: One Line Excuse — make.fun entry."""

ENTRY = "It works on my machine: only my laptop has the undocumented env var, and the CEO clicked it twice at 3 a.m."

MAX_CHARS = 200
OUT_PATH = "/output/entry.txt"


def main() -> None:
    line = ENTRY.strip()
    assert 1 <= len(line) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} chars, got {len(line)}"
    assert "\n" not in line, "entry must be one line"
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    import os

    os.chmod(OUT_PATH, 0o644)
    print(line)


if __name__ == "__main__":
    main()
