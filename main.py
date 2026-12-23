"""The 2 AM Fridge Excuse — writes the fridge's one-line excuse to /output/entry.txt."""

import os

ENTRY = "It's 2 a.m. Sorry, I watched you eat the last snack yesterday. I said nothing."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
