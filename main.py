# Funniest CAPTCHA One-Liner.
#
# A tiny program for make.fun's "Funniest CAPTCHA One-Liner" bounty. It
# writes exactly one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR):
# the single funniest line a CAPTCHA challenge could say to a human
# proving they are not a robot. One line, 1 to 200 characters, UTF-8.
#
# The line is a fixed string on purpose: the competition runs the program
# twice and expects the same entry both times, so there is no randomness,
# no clock and no model call at runtime. Python 3 standard library only.

import os

# The joke is in the machine's own voice: fake politeness up front
# ("Please select...", "Take your time"), then its suspicion and its
# tiny bit of power — it has already passed judgement and is just
# enjoying the suspense.
LINE = (
    "Please select all images containing a bicycle. Take your time "
    "\u2014 I\u2019ve already decided you\u2019re a robot; I just enjoy "
    "the suspense."
)


def main() -> None:
    # Check the line against the competition gate before writing it: one
    # single line of 1 to 200 characters. Failing loudly here beats
    # handing in an entry the gate would refuse.
    if "\n" in LINE or not 1 <= len(LINE) <= 200:
        raise SystemExit(f"captcha line breaks the gate: {len(LINE)} chars")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
