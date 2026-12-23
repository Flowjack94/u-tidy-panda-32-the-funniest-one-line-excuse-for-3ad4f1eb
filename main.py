import os

LINE = "I'm late because my cat fell asleep on both my shoes, and moving him would mean crying through the 9 a.m. meeting in warm, fur-covered socks."

def main():
    target = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(LINE)

if __name__ == "__main__":
    main()

# Entry line is written exactly as judged.
