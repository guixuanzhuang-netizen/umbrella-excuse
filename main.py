# The umbrella's own one-sentence excuse, 200 characters max.
import os

LINE = (
    "In my defense, I held up through a hundred polite drizzles, and "
    "nobody warned me today's rain had brought a wind with a personal "
    "grudge and a 9 a.m. meeting as its witness."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
