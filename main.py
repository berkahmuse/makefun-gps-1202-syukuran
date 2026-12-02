"""Where the GPS Finally Gives Up -- the witness-statement turn.

One spoken line from the device at the moment it stops helping. The
voice stays flat and navigational ("turn-by-turn" is the device's own
vocabulary for its job), then the job quietly changes: no more
guidance, only documentation. The menace is in how calmly it says so.

Running this program writes that single line to /output/entry.txt.
"""

import os
from pathlib import Path

LINE = "No more turn-by-turn. I'm taking witness statements now."

# The sealed gate: UTF-8 text, 1-200 characters, not only whitespace.
# The task adds one spoken line, so padding and line breaks are also
# refused here rather than silently changing how the line reads.
MIN_CHARS = 1
MAX_CHARS = 200


def validate(text: str) -> str:
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be a single unpadded line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars, gate allows "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    text.encode("utf-8")  # raises if the text cannot be UTF-8
    return text


def destination() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR"
    )
    folder = Path(override) if override else Path("/output")
    return folder / "entry.txt"


def main() -> None:
    payload = validate(LINE).encode("utf-8")
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    # Stage beside the target and rename over it, so a reader never
    # sees a half-written entry and a rerun replaces the previous
    # run's bytes exactly.
    staging = target.with_name(target.name + ".tmp")
    staging.write_bytes(payload)
    os.replace(staging, target)


if __name__ == "__main__":
    main()
