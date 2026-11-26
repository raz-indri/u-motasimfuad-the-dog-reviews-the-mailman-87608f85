import os

LINE = "He knocks, I bark, he leaves the goods and flees. Best delivery man ever. Worst coward ever. I would die for him. I would also eat him."

# The gate requires 1-200 characters; fail loudly instead of writing an
# invalid entry if the line ever grows past the limit.
MAX_CHARS = 200


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
