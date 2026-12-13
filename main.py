import os

LINE = "★☆☆☆☆ His free trial ended in April, the $19.99 didn't; he calls it a mystery charge, I call it our longest relationship."


def main() -> None:
    assert 1 <= len(LINE) <= 199
    assert LINE.strip()
    path = os.environ.get("ENTRY_PATH", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
