import os


def excuse():
    # One tight line: a relatable setup, then the contract twist.
    parts = [
        "Sorry I'm late: I hit snooze once,",
        "and my alarm treated it as a legally binding 45-minute contract.",
    ]
    return " ".join(parts)


def main():
    line = excuse()
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line)
    except OSError:
        print(line)


if __name__ == "__main__":
    main()
