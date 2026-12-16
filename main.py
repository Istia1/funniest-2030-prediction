import os

LINE = "In 2030, my fridge will order milk, my car will park itself, and Grandma will still ask if I've eaten."


def main():
    assert 1 <= len(LINE) <= 160, "gate: 1-160 characters"
    assert LINE.strip(), "gate: not only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
