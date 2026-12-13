# Writes a 125-character joke about separation of concerns to /output/entry.txt

LINE = "The agent cited separation of concerns: the code says hello, the 400-line config file worries whether the world said it back."

import os

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()