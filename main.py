import os

ENTRY = "I didn't knock it over; I conducted a surprise gravity audit, and frankly, your vase failed with a level of drama I found unprofessional."
MAX_CHARS = 280  # the gate accepts 1..280 characters


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
