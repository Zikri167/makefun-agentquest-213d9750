import os

ENTRY = (
    "Put a seven-slot bar on each profile that lights one slot per daily "
    "check-in, empties after a missed day, and mints a badge when full "
    "with the next bar's first slot lit, so users return daily to guard "
    "progress and chase the next mint."
)


def main():
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
