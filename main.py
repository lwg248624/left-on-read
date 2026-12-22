import os

LINE = (
    "I left you on read because your message deserved a real "
    "answer, and I have been workshopping one in the shower for three days."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
