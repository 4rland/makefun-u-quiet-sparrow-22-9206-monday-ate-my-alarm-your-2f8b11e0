"""Monday Ate My Alarm: one funny excuse line, 160 characters or fewer.

The joke is an escalating queue of small disasters rather than a single
failure: the alarm, the keys and the coffee each take their turn, and the
punchline reframes Monday as patiently lining them up.
"""

LINE = (
    "My alarm went off inside my gym bag, my keys were in yesterday's "
    "jeans mid-wash, and my coffee chose my only spare shirt — "
    "Monday doesn't attack, it queues."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert LINE.strip()
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        # Local runs outside the grading sandbox have no /output.
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)


if __name__ == "__main__":
    main()
