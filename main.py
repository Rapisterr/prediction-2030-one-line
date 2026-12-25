import os

LINE = (
    "In 2030, the hardest part of moving house will be transferring the "
    "doorbell, thermostat and vacuum to the buyer without also giving "
    "them your sleep schedule."
)


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 180 characters.
    assert 1 <= len(LINE) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
