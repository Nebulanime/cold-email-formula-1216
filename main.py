"""Write the make.fun cold email bounty entry to /output/entry.txt."""

import os


MAX_CHARS = 1000
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


ENTRY = """SUBJECTS: [Company] + [trigger in 3 words] | [Pain point] at [Company]? | How [peer company] cut [metric] [X]%

Hi [First name],
Saw [specific trigger: hiring/launch/post] at [Company] — teams at that stage usually hit [pain point] next.
We help [role] teams [outcome] without [usual cost/hassle]; [peer company] cut [metric] by [X]% in [timeframe].
Worth a look? Reply 'send' and I'll share the 2-minute breakdown — no call needed.

[Your name]

FOLLOW-UP (3 days later):
Hi [First name], floating this up — want the [peer company] breakdown, or should I close the loop?"""


def validate_entry(text):
    """Reject empty entries and entries over the bounty character limit."""
    if not text:
        raise ValueError("entry text must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry text exceeds the {MAX_CHARS}-character limit")


def write_entry(text):
    """Write the entry exactly as provided, without a trailing newline."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main():
    validate_entry(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
