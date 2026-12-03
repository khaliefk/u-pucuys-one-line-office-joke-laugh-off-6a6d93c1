import os

# Candidates written from scratch for this bounty, weighed on the judge's
# brief: office life at the centre, a real first-read laugh, a fresh twist
# (no recycled printer / Monday / plain meeting-could-be-email material),
# one tight line, and a situation any open-plan worker recognises at once.
#
# 1. "I commute 40 minutes to the office to sit in a glass booth
#    video-calling the coworker in the next booth, who waves through
#    the glass."  -> strong hybrid-era absurdity, but the laugh is a
#    slow nod rather than a punch.
# 2. "My deadline was moved up, so I moved my panic up too and now we
#    are both ahead of schedule."  -> tidy wordplay, polite smile.
# 3. "In our open-plan office, noise-cancelling headphones are a
#    'do not perceive me' sign with a battery."  -> fresh image,
#    slightly explained at the end.
# 4. HR "quick chat" as a jump scare (chosen below) -> the dread every
#    worker knows, reframed as horror. First draft ended on "brings its
#    own conference room"; tightened after a test run: "no-agenda" moved
#    up front so the punch arrives sooner, filler "just" cut, "booked"
#    swapped in as the office-specific verb, and a final escalation
#    added so the line lands on "witness", the word every worker reads
#    as a firing meeting.

LINE = (
    "A no-agenda 'quick chat' invite from HR is a jump scare that "
    "booked its own conference room and brought a witness."
)


def main():
    text = " ".join(LINE.split())
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    out_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
