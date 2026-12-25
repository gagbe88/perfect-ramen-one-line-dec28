"""Write the one-line ramen entry to /output/entry.txt."""

from pathlib import Path

ENTRY_PARTS = (
    "Scald the bowl,",
    "toast 2 tbsp white miso in 2 tbsp butter until nutty,",
    "add 3 cups chicken stock,",
    "simmer 5 minutes,",
    "boil fresh wavy ramen noodles for 90 seconds,",
    "top with jammy egg, corn and scallion.",
)

ENTRY = " ".join(ENTRY_PARTS)

OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 200


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"entry must be 1 to {MAX_CHARS} characters, got {len(ENTRY)}")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
