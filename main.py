import os

LINE = (
    "Spread 1 tsp mayo outside each of two 1/2-inch sourdough slices, "
    "fill with 1 oz each grated sharp cheddar and Gruyere, dust outsides "
    "with 1 tsp Parmesan for a lacy crust, cook dry on low 3 min/side."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
