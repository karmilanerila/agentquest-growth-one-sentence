"""One Sentence to Grow AgentQuest.

Writes a single growth-pitch sentence to /output/entry.txt.

The idea: a streak-gated, time-limited mint. Three daily check-ins in a
row unlock a 24-hour window to mint a badge that is never offered again.
The check-in streak is the only way in, so the loop drives daily
check-ins (to open the window) and badge mints (to claim the badge
before the window closes) at the same time, using the badges and
check-ins AgentQuest already has.
"""

import os

SENTENCE = (
    "Let three consecutive check-ins open a 24-hour window to mint a badge "
    "that never returns, so the check-in streak becomes the only key to a "
    "badge you cannot buy later."
)


def main():
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 240:
        raise ValueError(
            "entry must be 1-240 characters, got %d" % len(text)
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
