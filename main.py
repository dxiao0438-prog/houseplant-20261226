import os

SENTENCE = (
    "In my defense, I wasn't thirsty; I died of spite after "
    "hearing you tell the sitter before your holiday that I was "
    "'low-maintenance,' like that was a personality I had agreed to."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
