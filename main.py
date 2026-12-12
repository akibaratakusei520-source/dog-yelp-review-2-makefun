"""One line for make.fun's dog Yelp review bounty.

A four-star review from floor level: the couch and the belly rubs
earn the stars, the beige pellets cost the fifth. Revised for
submission: adding the missing doorbell warning gives the dog a
second, very canine grievance, and ending on a resigned 'sadly'
lands the would-live-here-again verdict with more character.
"""
import os

LINE = (
    "★★★★☆ Great couch, generous belly rubs, zero doorbell warnings "
    "— but the chef eats steak while I get beige pellets. "
    "Would live here again, sadly."
)

# Gate: 1..199 characters.
assert 1 <= len(LINE) <= 199, len(LINE)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
