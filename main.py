"""A tiny invented holiday you can celebrate right now.

Big holidays need planning, travel and matching outfits,
so a tiny holiday should ask for almost nothing at all:
a warm drink, both hands, ten quiet seconds, and a small
act of forgiveness aimed at the morning that just happened.
Naming it National Warm Mug Day gives that pause a title
grand enough to feel official, which is half the charm.
The celebration is deliberately doable today, anywhere,
with whatever mug is already sitting beside the keyboard.
That is the whole idea I wanted to protect in one line:
a holiday small enough to keep, warm enough to remember,
and short enough to celebrate before the drink goes cold.
"""

from pathlib import Path

ENTRY = "National Warm Mug Day: hold any warm drink with both hands for ten seconds and forgive the morning completely."


def tiny_holiday_fits_the_cap(text: str) -> bool:
    """Check the holiday fits inside 140 characters total.

    The bounty wants a holiday name plus a one-line way
    to celebrate it, all inside 140 characters, so this
    helper rejects newlines and any version that loses
    the warm drink, both hands or the morning forgiveness.
    """
    return (
        "\n" not in text
        and len(text) <= 140
        and text.count(".") == 1
        and "Warm Mug Day" in text
        and "both hands" in text
        and "morning" in text
    )


def tiny_holiday_signature() -> str:
    """Return a compact signature built from the entry itself.

    The signature mixes the character length with the word
    count, so a quick glance can tell whether the holiday
    still has the same shape without printing it in full.
    The prefix marks it as this tiny holiday entry line.
    """
    words = ENTRY.replace(":", " ").split()
    return f"tiny-holiday:{len(ENTRY)}chars:{len(words)}words"


def main() -> None:
    assert tiny_holiday_fits_the_cap(ENTRY), "entry must be one holiday line within 140 characters"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
