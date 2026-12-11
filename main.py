from pathlib import Path

# One line, 176 chars: the popup itself speaks, brutally honest.
# Specifics: 40 unsaved tabs, unsent 2 a.m. email, 60-second countdown,
# and the fake choice at the end — the restart lands at the worst moment.
LINE = "Restart required to install updates. We didn't save your 40 tabs, we won't apologize, and your unsent 2 a.m. email dies in 60 seconds — click Restart and call it your decision."


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
