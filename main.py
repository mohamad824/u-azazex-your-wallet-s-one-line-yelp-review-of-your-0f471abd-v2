import os

PARTS = [
    "★★☆☆☆ Service is warm, seating is his back pocket,",
    "but management bought a $140 espresso machine to 'save on coffee,'",
    "then subscribed to $22 beans he grinds wrong.",
    "Would not be sat on again.",
]
LINE = " ".join(PARTS)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
