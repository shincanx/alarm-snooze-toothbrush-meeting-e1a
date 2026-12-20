"""Toothbrush Started the Meeting.

One-line text from an alarm clock after the fifth snooze: the morning
routine has carried on without its owner, down to the toothbrush chairing
the 9 a.m. meeting.
"""

import os

TEXT = "Fifth snooze logged. Your toothbrush has started the 9 a.m. meeting without you."


def entry_path():
    """Resolve the output file, honouring MAKEFUN_OUTPUT_DIR when set."""
    return os.path.join(os.environ.get('MAKEFUN_OUTPUT_DIR','/output'),'entry.txt')


def main():
    path = entry_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
