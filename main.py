"""Write the one-line Python entry to /output/entry.txt."""

import os


def entry_text():
    """Return the exact entry text."""
    return r'''exec("for y in range(-12,13):\n print(''.join('#' if abs((lambda c: [z:=0] and [z:=z*z+c for _ in range(30)] and z)(complex(x/30,y/15)))<2 else ' ' for x in range(-60,61)))")'''


def output_path():
    """Return the destination path for the entry."""
    return os.path.join(os.sep, "output", "entry.txt")


def ensure_parent_dir(path):
    """Create the parent directory of path if needed."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    return parent


def write_entry(path, text):
    """Write text to path as UTF-8 bytes, exactly as given."""
    ensure_parent_dir(path)
    data = text.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    return len(data)


def main():
    """Write the entry and return a success code."""
    write_entry(output_path(), entry_text())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
