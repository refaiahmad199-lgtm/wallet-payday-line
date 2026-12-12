import os

TEXT = "Yesterday I was stuffed with a full paycheck; by 9:04 a.m. rent, his cousin's wedding envelope, and a $63 'small treat' that arrived as shoes had gutted me — I'm not a wallet now, I'm the receipt."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)
    print(TEXT)


if __name__ == "__main__":
    main()
