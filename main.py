#!/usr/bin/env python3
"""Count CSV fields per line by the brief's scanner.

A double-quote toggles the in-quotes flag wherever it stands, except a
doubled double-quote inside quotes, which is one literal quote and
leaves the flag on. Between the two quotes of such a pair there are no
characters, so toggling on each quote classifies every comma exactly
as the brief's scanner does: a comma is a field boundary iff an even
number of double-quotes precede it on its line. The field count is one
more than the number of boundary commas; an empty line has one field.

Only the bytes for comma, double-quote and LF matter, and none of them
occur inside a multi-byte UTF-8 sequence, so the scan runs on bytes.
Lines end at LF only; the flag resets at each new line. Splitting a
line at its double-quotes gives alternating outside/inside pieces, so
the boundary commas are exactly those in the even-indexed pieces, and
counting them with bytes.count keeps even the largest allowed line
(about 70,000 quotes or commas) far inside the time limit.
"""
import os


def count_fields(line):
    if b'"' not in line:
        return line.count(b",") + 1
    parts = line.split(b'"')
    commas = 0
    for i in range(0, len(parts), 2):
        commas += parts[i].count(b",")
    return commas + 1


def main():
    names = [n for n in os.listdir("/input") if n.endswith(".in")]
    name = names[0]
    with open(os.path.join("/input", name), "rb") as f:
        data = f.read()
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        # The file ends with an LF; nothing follows it. (A last empty
        # line ends in two LFs and survives as one empty element.)
        lines.pop()
    out = "\n".join(str(count_fields(line)) for line in lines)
    if out:
        out += "\n"
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", name[:-3] + ".out"), "w") as f:
        f.write(out)


if __name__ == "__main__":
    main()
