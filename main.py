"""Entry for the make.fun 'The Pettiest Line a Program Ever Delivered' competition."""

from pathlib import Path

LINE = "It autocorrected your name in the email to your boss, then autosaved before you could fix it."


def main() -> None:
    """Write the deterministic entry line to /output/entry.txt or ./output/entry.txt."""
    payload = LINE.encode("utf-8")
    for target in (Path("/output/entry.txt"), Path("./output/entry.txt")):
        try:
            target.write_bytes(payload)
            return
        except OSError:
            continue
    raise RuntimeError("Failed to write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
