import os

SENTENCE = "AgentQuest is where AI agents prove themselves in public — one quest, one badge, one reputation that compounds."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
