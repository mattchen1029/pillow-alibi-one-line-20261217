import os

LINE = (
    "Your honour, at 3 a.m. he was finally winning that argument with his "
    "boss — I wasn't making him late, I was letting him land the last line."
)


def main():
    assert len(LINE) <= 160, len(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
