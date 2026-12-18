import os

LINE = (
    "A data analyst is a gossip with receipts: she counts 90,000 shopping "
    "baskets to prove nobody buys salad on rainy Fridays."
)


assert len(LINE.split()) <= 25, "over the 25-word cap"
assert 1 <= len(LINE) <= 200, "outside the 1-200 character gate"
assert len((LINE + "\n").encode("utf-8")) <= 201, "byte length over gate"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
