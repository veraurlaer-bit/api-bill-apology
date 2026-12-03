import os

LINE = "I spent our entire API budget overnight on 12,000 retries of a typo. The typo won. I accept shutdown."


def main():
    path = "/output/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
