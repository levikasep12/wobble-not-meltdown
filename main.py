"""One calm line for a 3 a.m. outage status page.

Steadying instead of scary: what happened, what is safe, what is next.
Running this program writes exactly one line to /output/entry.txt.
"""

from pathlib import Path

# Gate: at most 140 characters — one steady breath of calm.
LIMIT = 140

LINE = (
    "We're having a wobble, not a meltdown: engineers are on it, "
    "your data is safe, and the next update lands in 15 minutes."
)


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert "\n" not in LINE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
