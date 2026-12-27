#!/usr/bin/env python3
"""Balanced brackets checker for make.fun program/v1.

Protocol: the only file in /input is <id>.in; write /output/<id>.out.
One lowercase true/false verdict per input line, in input order.

A line ends at LF and nowhere else, so the input is handled as bytes:
the six bracket characters and LF are ASCII, and no byte of a multi-byte
UTF-8 character can equal an ASCII byte. Deleting every byte except
()[]{} and LF therefore removes exactly the characters the brief says to
ignore -- text, emoji, a byte-order mark, NUL, vertical tab, form feed,
U+0085, U+2028, U+2029, angle brackets and look-alike brackets -- while
keeping every line boundary, empty lines included. What remains is
checked with an explicit stack of expected closers (no recursion, so
nests 10,800 deep are fine), one line at a time.
"""

import os
from pathlib import Path

_LF = 0x0A
# Expected closer for each opener byte; 0 for every other byte.
_CLOSER_FOR = [0] * 256
_CLOSER_FOR[ord("(")] = ord(")")
_CLOSER_FOR[ord("[")] = ord("]")
_CLOSER_FOR[ord("{")] = ord("}")
# Every byte except the six brackets and LF is deleted before checking.
_KEEP = frozenset(b"()[]{}\n")
_DELETE = bytes(byte for byte in range(256) if byte not in _KEEP)


def verdicts(data: bytes) -> bytes:
    """Return one b'true\\n' / b'false\\n' per LF-terminated line."""
    closer_for = _CLOSER_FOR
    out = []
    append = out.append
    stack = bytearray()  # closers expected, innermost last
    failed = False
    for byte in data.translate(None, _DELETE):
        if byte == _LF:
            append(b"false\n" if failed or stack else b"true\n")
            stack.clear()
            failed = False
        elif failed:
            continue  # verdict already false; just scan to the LF
        elif closer_for[byte]:
            stack.append(closer_for[byte])
        elif stack and stack[-1] == byte:
            stack.pop()
        else:
            failed = True
    if data and data[-1] != _LF:
        # Defensive: the brief promises a trailing LF, but a final line
        # without one still gets its verdict rather than being dropped.
        append(b"false\n" if failed or stack else b"true\n")
    return b"".join(out)


def main() -> None:
    input_dir = Path(os.environ.get("INPUT_DIR", "/input"))
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    for source in sorted(input_dir.glob("*.in")):
        result = verdicts(source.read_bytes())
        (output_dir / (source.stem + ".out")).write_bytes(result)


if __name__ == "__main__":
    main()
