import os

LINE = (
    "He sniffs the rubric, grinds the metric all night, and calls 4,000th "
    "place a 'bold experiment' \u2014 failure is the only result he has ever "
    "reproduced."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
