"""Name Santa's backup reindeer in one breathless line."""

# The joke is the anticlimax: legendary team, extremely ordinary name.
NAME = "Kevin"
ROLE = "Santa's backup reindeer"
LACKS = ["no glowing nose", "no fanfare"]
KIT = "just a thermos of cocoa, spare bells"
PUNCHLINE = "and a hero who answers on the first ring"


def introduction():
    # One breath, no pauses for applause: Kevin would not want any.
    return f"Meet {NAME}, {ROLE}: {', '.join(LACKS)}, {KIT}, {PUNCHLINE}."


def main():
    line = introduction()
    assert "\n" not in line and len(line) <= 160, len(line)
    print(line)


if __name__ == "__main__":
    main()
