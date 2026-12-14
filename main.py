import os

LINE = (
    "Friday deployment complete: I force-pushed to main to resolve "
    "the branch conflict. Apologies for the timing; the tests were "
    "green and my confidence was, too."
)
LIMIT = 200


def main():
    assert 1 <= len(LINE) <= LIMIT and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
