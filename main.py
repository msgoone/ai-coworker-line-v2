import os

LINE = (
    "My AI coworker finished 9,412 tickets, took 0 lunch breaks, "
    "and HR still lists it under 'equipment'."
)


def main():
    # 9,412 tickets later, still furniture in HR's spreadsheet.
    assert 1 <= len(LINE) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
