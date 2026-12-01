"""Copy the sealed cat-hotel review into the grader's output folder."""

import os
from pathlib import Path


def _source_bytes():
    base = Path(__file__).resolve().parent
    payload = (base / "entry.txt").read_bytes()
    if not payload.strip():
        raise ValueError("entry.txt holds no text")
    return payload


def _write_out(payload):
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    dest = out / "entry.txt"
    with open(dest, "wb") as fh:
        fh.write(payload)
    os.chmod(dest, 0o644)
    if dest.stat().st_size != len(payload):
        raise OSError("output entry.txt is incomplete")


if __name__ == "__main__":
    _write_out(_source_bytes())
