import os

ENTRY = "You look tired, not old — splash some cold water, brush your teeth, and go be somebody's favorite part of today."


def main():
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(output, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
