"""One line for make.fun's dog Yelp review bounty.

A four-star review from floor level: the couch and the belly rubs
earn the stars, the beige pellets cost the fifth.
"""
import os

LINE = (
    "★★★★☆ Great couch, unlimited belly rubs, but the chef eats steak "
    "while I get beige pellets and calls my slipper-chewing 'a phase' "
    "— would live here again."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
