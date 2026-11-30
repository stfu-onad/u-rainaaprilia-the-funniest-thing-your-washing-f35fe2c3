"""The funniest thing my washing machine would say.

One line, in the machine's own voice: smug about the coin it found,
wounded about a decade of stains, and charging hazard pay for both.
"""

LINE = "I found a coin in your jeans and I'm keeping it. Ten years of your stains \u2014 consider it hazard pay."


import os


def main() -> None:
    # The gate wants 1-280 UTF-8 characters, one line, not only whitespace.
    text = LINE.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars"
    assert "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
