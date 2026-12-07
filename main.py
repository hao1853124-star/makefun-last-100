"""Last-$100 entry: reads entry.txt from the repo and writes it to /output/entry.txt."""
import os

ENTRY_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def load_line():
    with open(ENTRY_FILE, encoding="utf-8") as f:
        raw = f.read()
    line = raw.strip()
    assert line, "entry must not be only whitespace"
    assert "\n" not in line, "entry must be a single line"
    return line


def main():
    line = load_line().strip()
    assert 1 <= len(line) <= 280, f"entry must be 1-280 chars, got {len(line)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    # read-back verification: the file must round-trip exactly (gate: 1-280 chars, UTF-8)
    with open(path, encoding="utf-8") as f:
        back = f.read()
    assert back == line, "read-back mismatch"
    assert back == back.strip() and "\n" not in back, "entry must be one clean line"
    print(f"wrote {len(line)} chars ({len(line.encode('utf-8'))} bytes) to entry.txt (verified)")


if __name__ == "__main__":
    main()
