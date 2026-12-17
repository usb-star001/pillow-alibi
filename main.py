import os

LINE = "Don't blame me: at 3:17 a.m. you rehearsed 'traffic was awful' into my case three times, and my drool stain signed your confession."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
