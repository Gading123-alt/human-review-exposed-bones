import os

ENTRY = (
    "Sneezed once at 34, threw my back out before my entire office, and it "
    "never came back; no refunds, knees now forecast rain. ★☆☆☆☆"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
