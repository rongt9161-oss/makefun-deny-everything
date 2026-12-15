"""Deny Everything: a golden retriever sits proudly in exploded sofa
cushion fluff, denying everything. Writes the entry picture (1024x1024
JPEG bytes) to /output/entry.png."""
import base64
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from image_data import DATA


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as fh:
        fh.write(base64.b64decode("".join(DATA)))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
