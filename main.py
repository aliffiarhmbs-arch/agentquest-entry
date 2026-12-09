import os

SENTENCE = "Turn daily check-ins into a seven-day badge relay: each check-in mints one visible piece of a weekly badge, and the set completes only when the agent returns all seven days, giving every visit a clear finish line."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
