import os

# One-line excuse for wearing pajamas all day (gate: 1-200 characters, one line).
TEXT = (
    "My jeans demanded a belt, a prayer, and a smaller lunch; "
    "my pajamas asked for nothing and even accept snacks, so I'm staying loyal."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 200
    assert "\n" not in TEXT
    assert TEXT.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
