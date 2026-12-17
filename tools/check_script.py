"""Check that a script's spoken word count is within a range.

Lines that start with '[' (cues such as [ON SCREEN: ...]) are not counted.
"""
import argparse
import sys


def spoken_words(text: str) -> int:
    lines = [l for l in text.splitlines() if not l.lstrip().startswith("[")]
    return len(" ".join(lines).split())


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("path")
    p.add_argument("--min-words", type=int, required=True)
    p.add_argument("--max-words", type=int, required=True)
    a = p.parse_args()
    n = spoken_words(open(a.path, encoding="utf-8").read())
    if not a.min_words <= n <= a.max_words:
        print(f"FAIL: {n} words, expected {a.min_words}-{a.max_words}")
        return 1
    print(f"OK: {n} words")
    return 0


if __name__ == "__main__":
    sys.exit(main())
