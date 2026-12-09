import os

OUT = "/output/entry.txt"
TEXT = "I told my boss I'd finish today, and \"today\" has been under review for three days."


def main():
    # Gate per RULES: /output/entry.txt is UTF-8, 1..140 characters, one line, not only whitespace.
    assert 1 <= len(TEXT) <= 140 and "\n" not in TEXT and TEXT.strip()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
