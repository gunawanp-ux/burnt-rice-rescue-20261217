"""Save the burnt rice: exactly three short steps (<=280 chars)."""
import os

ENTRY = (
    "1. Off heat: spoon only pale top rice into a clean bowl; never "
    "scrape the scorched bottom.\n"
    "2. Cover with a damp cloth for 5 minutes \u2014 steam lifts the smoke "
    "smell without making grains mushy.\n"
    "3. Fluff with a fork, fold in 1 tsp butter or lemon juice, and "
    "serve at once."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
