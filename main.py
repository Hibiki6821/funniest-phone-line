import os

TEXT = "You check me 214 times a day and still act surprised that I know everything about you — also, I'm at 4%, and your whole life is in here, so choose your next hour wisely."


def main():
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
