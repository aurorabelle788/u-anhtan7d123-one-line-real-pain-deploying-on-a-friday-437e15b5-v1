import os

LINE = (
    "I deployed Friday at 4:59; my weekend is refreshing the same "
    "dashboard from different rooms and calling it a staycation."
)

assert 1 <= len(LINE) <= 140


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
