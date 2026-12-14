import os

LINE = 'I asked my AI to plan a surprise party for my wife; it sent her a calendar invite titled "Surprise Party."'


def main() -> None:
    # Gate: UTF-8 text, 1-140 characters, one line, not only whitespace.
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
