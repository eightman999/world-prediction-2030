import os

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
ENTRY_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
ENTRY_TEXT = (
    "In 2030, meetings will be attended by everyone's AI doubles while "
    "the actual humans finally take the nap they scheduled back in 2026."
)


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(ENTRY_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
