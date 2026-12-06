import os

ROAST = "Your 4,000-line utils.py imports itself twice, your tests mock the database they claim to test, and your README promises the rewrite you abandoned in 2021."

def main():
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")

if __name__ == "__main__":
    main()
