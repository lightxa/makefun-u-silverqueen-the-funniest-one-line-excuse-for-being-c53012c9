import os

LINE = (
    "Sorry, I'm late because my toddler put my keys in the dog's bowl "
    "and charged me one grape to get them back."
)


def main():
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
