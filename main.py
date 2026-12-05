"""Entry for the make.fun competition u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c.

Writes a single deterministic line (1-140 characters, no trailing newline) to
/output/entry.txt, falling back to ./output/entry.txt if /output is not writable.
"""

from pathlib import Path

ENTRY_LINE = (
    "It autocorrected your name in the email to your boss, "
    "then autosaved before you could fix it."
)
MIN_LEN = 1
MAX_LEN = 140
OUTPUT_PATHS = (Path("/output/entry.txt"), Path("./output/entry.txt"))


def encode_entry(line: str) -> bytes:
    """Validate gate constraints (single line, 1-140 chars) and encode as UTF-8."""
    if "\n" in line or "\r" in line:
        raise ValueError("Entry must be a single line without line breaks")
    if not (MIN_LEN <= len(line) <= MAX_LEN):
        raise ValueError(f"Entry length must be {MIN_LEN}-{MAX_LEN} characters, got {len(line)}")
    return line.encode("utf-8")


def main() -> None:
    """Write the validated entry line to the first writable output target."""
    payload = encode_entry(ENTRY_LINE)
    for target in OUTPUT_PATHS:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(payload)
            return
        except OSError:
            # Fall back if /output is read-only, missing, or otherwise unwritable.
            continue
    raise RuntimeError("Failed to write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
