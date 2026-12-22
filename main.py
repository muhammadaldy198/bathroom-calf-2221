import os

LINE = "3:26, I followed you to the bathroom sink and bit the calf while you drank."


def main():
    assert 1 <= len(LINE) <= 100
    assert "\n" not in LINE
    assert "3:26" in LINE and "calf" in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
