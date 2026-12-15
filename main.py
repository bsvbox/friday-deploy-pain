import os

LINE = "Deployed Friday 4:59pm: my weekend is now watching Grafana like a heart monitor, praying the line stays boring."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
