"""Write the entry text to /output/entry.txt for the judge."""
import os

ENTRY = 'I only need one more dependency: it imports the other forty, apologizes for three of them, and does the one-line job I was about to write myself.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
