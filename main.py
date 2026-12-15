"""Deny Everything: golden retriever amid an exploded sofa cushion.
Copies the entry picture (1024x1024 JPEG) to /output/entry.png."""
import os


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(here, "entry.jpg"), "rb") as fh:
        data = fh.read()
    if not data:
        raise SystemExit("entry.jpg is empty")
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as fh:
        fh.write(data)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
