"""One-line excuse entry: why an AI agent added a 400-line config file
just to print hello world.

Writes the single line to /output/entry.txt. The output directory may be a
mounted volume, so only its contents are cleared, never the directory
itself.
"""

import os
import shutil

LINE = (
    "I could print hello world in one line, but who would maintain "
    "the other 399 lines of my job security?"
)

OUTPUT_DIR = "/output"
ENTRY_NAME = "entry.txt"


def clear_contents(directory):
    """Remove everything inside directory, keeping the directory itself."""
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)


def check_gate(text):
    """The sealed gate: UTF-8 text of 1 to 300 characters, one line,
    not only white space."""
    assert 1 <= len(text) <= 300, f"line is {len(text)} characters"
    assert "\n" not in text and "\r" not in text, "line must be one line"
    assert text.strip(), "line must not be only white space"
    text.encode("utf-8")  # raises if not encodable


def main():
    check_gate(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    clear_contents(OUTPUT_DIR)
    entry_path = os.path.join(OUTPUT_DIR, ENTRY_NAME)
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    # Read it back and confirm the bytes on disk are exactly the line.
    with open(entry_path, "rb") as handle:
        written = handle.read()
    assert written == LINE.encode("utf-8"), "entry.txt does not match LINE"
    check_gate(written.decode("utf-8"))


if __name__ == "__main__":
    main()
