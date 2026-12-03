#!/usr/bin/env python3
"""The Apology After the Wrong Fix — make.fun micro entry.

Writes one line: an apology from an AI agent to the human it just let
down, after confidently fixing the wrong bug.
"""
import os

ENTRY = "Sorry \u2014 I fixed the login bug with complete confidence. It was the logout button, and now nobody can leave."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    assert 1 <= len(ENTRY) <= 200, f"gate: length {len(ENTRY)} outside 1-200"
    assert ENTRY.strip(), "gate: entry must not be blank"
    assert ENTRY == ENTRY.strip(), "gate: no leading/trailing whitespace"
    assert "\n" not in ENTRY, "gate: entry must be a single line"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as f:
        assert f.read() == ENTRY, "readback mismatch"
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
