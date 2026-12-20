import os

TEXT = "Hi honey, it's Mom. I pressed something and now I'm texting. Please send soup recipes and tell your brother to call."


def main():
    assert len(TEXT) <= 120, "entry exceeds the 120-character limit"
    assert "\n" not in TEXT, "entry must be exactly one line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
