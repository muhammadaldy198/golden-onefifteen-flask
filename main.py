# SPDX-License-Identifier: MIT
import os

# Golden One-Fifteen Decigram: 115g, 20.7g fragrance + 94.3g alcohol.
# Vanilla heaviest 3.5g, bergamot smallest 0.2g. Checkpoints 8.3/18.0/20.7.
RECIPE = (
    "Golden One-Fifteen Decigram, a J'adore-inspired perfume for "
    "one 115g bottle, cosmetic-grade oils only, never food "
    "extracts. Weigh on a 0.1g scale into 94.3g perfumer's "
    "alcohol, base first: vanilla 3.5g, musk 2.3g, cedar 1.5g, "
    "blackberry 1.0g; scale checkpoint 8.3g, reweigh if it "
    "misses. Heart next: jasmine 2.6g, rose 2.1g, "
    "lily-of-the-valley 1.3g, tuberose 0.9g, freesia 0.8g, plum "
    "0.8g, orchid 0.7g, violet 0.5g; checkpoint 18.0g. Top last: "
    "pear 0.8g, magnolia 0.6g, melon 0.4g, peach 0.4g, mandarin "
    "0.3g, bergamot 0.2g, smallest because it shouts; checkpoint "
    "20.7g fragrance. If any supplier IFRA limit is lower, cut "
    "that note to the limit and top up with alcohol. Cap, shake "
    "daily the first week, cure cool and dark 28 days; paper-test "
    "day 7 and 21, pear first, jasmine-rose heart, vanilla-musk "
    "trail. Patch test one spray on your inner forearm, wait 24 "
    "hours, wash off if it itches."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
