"""Entry for make.fun bounty "The Pillow's Alibi: One Funny Line".

Writes the pillow's one-line defence to /output/entry.txt.
The line is spoken by the pillow, objecting in court: the owner snoozed
the 6:00 alarm four times with his face buried in the pillow, then
blamed the very witness he drools on every night.
"""

import os

LINE = (
    "I object: he snoozed the 6:00 alarm 4 times with his face in me, "
    "then blamed the witness he drools on every night."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def check_line(line):
    """Mirror the sealed gate: UTF-8 text of 1 to 160 characters."""
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if len(line) > 160:
        raise ValueError("line exceeds 160 characters")
    line.encode("utf-8")  # raises if not encodable


def prepare_output_dir(path):
    """Create the output directory if needed and empty its contents.

    The directory itself is never removed: a grader may run this program
    with a read-only parent, where deleting the directory would fail.
    """
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.isfile(target):
            os.remove(target)


def main():
    check_line(LINE)
    prepare_output_dir(OUTPUT_DIR)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
