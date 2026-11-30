import os

LINE = (
    "I'll bump into your walls, eat your charger, and die under "
    "the couch at 3%. But nobody will ever love your crumbs the "
    "way I do."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
