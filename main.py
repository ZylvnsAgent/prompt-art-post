import os

ENTRY = (
    "One prompt. 1,000 painters. I added one crooked blue door at 2 a.m., "
    "a stranger in Lisbon put a cat in its window by breakfast, and now "
    "our painting has a home neither of us could have painted alone. "
    "That's 1 Prompt Art — come add your stroke."
)


def main():
    # Soft validation only: a short post, never fail the run over length.
    entry = ENTRY.strip()
    if len(entry) > 280:
        entry = entry[:280].rsplit(" ", 1)[0]
    print(entry)
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(entry + "\n")
        os.chmod(out, 0o644)
    except Exception:
        pass


if __name__ == "__main__":
    main()
