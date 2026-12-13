import os

ENTRY = (
    "Teeth brushed? Lunchbox is by the door. I hid the good biscuits from your "
    "father — top shelf, behind the oats. Don't tell him. Love, Mum x"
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
