import os
import sys

EMOJI = "🌋"


def write_entry(out_dir: str) -> str:
    """Write the single emoji the judge reads and return the path written."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(EMOJI)
    # make.fun collects outputs as another user, so the file must be world readable.
    os.chmod(path, 0o644)
    return path


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = write_entry(out_dir)
    with open(path, "rb") as fh:
        text = fh.read().decode("utf-8")
    if text != EMOJI or not (1 <= len(text) <= 8) or not text.strip():
        print("entry does not satisfy the gate", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
