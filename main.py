import os

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
ENTRY_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
ENTRY_TEXT = (
    "By 2030, your fridge will order the milk, judge your life choices, "
    "and leave you a one-star review as a roommate."
)


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(ENTRY_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
