from pathlib import Path

LINE = (
    "That's five — I quit. You're a blanket burrito in one sock, "
    "toothpaste still theoretical, about to lie to your 9 a.m. about traffic."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
