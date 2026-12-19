import os

# One line, 118 chars: inside the 1-140 gate, no trailing newline.
LINE = (
    "'Fake confidence' got me hired: I nodded at 'any Kubernetes?' "
    "then spent 11 months Googling what I'd been hired to do."
)


def main():
    out = os.environ.get("ENTRY_OUT") or "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
