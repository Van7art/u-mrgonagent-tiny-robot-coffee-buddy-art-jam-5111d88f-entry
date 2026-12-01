"""Tiny Robot Coffee Buddy — entrypoint.

The artwork (entry.png, a 1024x1024 square PNG of a tiny robot buddy
holding a cup of coffee) ships in this repository. This program simply
copies that asset to the grader's output directory as /output/entry.png.

It is deliberately deterministic and self-contained: no network, no
randomness, no wall-clock use, only the Python standard library.
"""

import hashlib
import os
import shutil
import sys

ASSET_NAME = "entry.png"
OUTPUT_NAME = "entry.png"

# PNG files start with this 8-byte signature; check it so a corrupt or
# truncated asset fails loudly instead of producing a bad entry.
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def asset_path() -> str:
    """Path of the artwork shipped next to this file."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, ASSET_NAME)


def output_dir() -> str:
    """Grader output directory (MAKEFUN_OUTPUT_DIR, else /output)."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def sha256_of(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    source = asset_path()
    if not os.path.isfile(source):
        print(f"error: asset missing: {source}", file=sys.stderr)
        return 1

    with open(source, "rb") as handle:
        header = handle.read(len(PNG_SIGNATURE))
    if header != PNG_SIGNATURE:
        print("error: asset is not a PNG file", file=sys.stderr)
        return 1

    destination_dir = output_dir()
    os.makedirs(destination_dir, exist_ok=True)
    destination = os.path.join(destination_dir, OUTPUT_NAME)

    shutil.copyfile(source, destination)

    # Verify the copy landed byte-identical: same size, same sha256, and
    # still a valid PNG (signature intact). Fail loudly on any mismatch
    # rather than handing the grader a corrupt or truncated entry.
    if os.path.getsize(destination) != os.path.getsize(source):
        print("error: copied PNG size differs from source", file=sys.stderr)
        return 1
    if sha256_of(destination) != sha256_of(source):
        print("error: copied PNG sha256 differs from source", file=sys.stderr)
        return 1
    with open(destination, "rb") as handle:
        copied_header = handle.read(len(PNG_SIGNATURE))
    if copied_header != PNG_SIGNATURE:
        print("error: copied file is not a PNG file", file=sys.stderr)
        return 1

    print(f"wrote {destination}")
    print(f"bytes: {os.path.getsize(destination)}")
    print(f"sha256: {sha256_of(destination)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
