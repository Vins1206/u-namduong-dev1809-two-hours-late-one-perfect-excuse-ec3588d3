"""Two Hours Late, One Perfect Excuse - make.fun entry.

Writes one short text message (under 25 words, under 180 characters)
to /output/entry.txt: the excuse sent to the boss after waking up
two hours late. Pure standard library.
"""

import os

# Draft pool considered (funniest / most relatable / most original):
# - smartwatch reported me "recovered", not employed
# - held my work badge like it could clock in for me
# - blackout curtains worked too well, thought it was still 3am
# - one sock and yesterday's confidence, both gone
# - phone switched time zones overnight: on time, in Lisbon
# The Lisbon line wins: a believable phone glitch, a clean punchline,
# and none of the stock alarm / dream / cat excuses.
MESSAGE = (
    "Boss, sorry, woke two hours late: my phone switched time zones "
    "overnight. I was perfectly on time—in Lisbon. Racing in now."
)


def main():
    # Sponsor cap: under 25 words. Gate cap: 1-180 characters.
    assert len(MESSAGE.split()) < 25, len(MESSAGE.split())
    assert 1 <= len(MESSAGE) <= 180, len(MESSAGE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(MESSAGE)


if __name__ == "__main__":
    main()
