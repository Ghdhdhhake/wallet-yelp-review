"""Your Wallet's One-Line Yelp Review of Your Spending.

A worn-out wallet reviews the person who keeps emptying it: one line,
star-rating energy, and the specifics only a wallet would know.
"""

import os

# The review. One star, because the meditation app alone has earned it:
# billed every month since March, opened exactly never. The 2:47 a.m.
# taco run (eleven dollars of delivery fees wrapped around a six-dollar
# taco) and the frog memecoin he calls a retirement plan did the rest.
REVIEW = (
    "★☆☆☆☆ He pays $11 in delivery fees on a $6 taco at 2:47 a.m., "
    "still pays $14.99/mo for a meditation app unopened since March, "
    "and called a frog memecoin 'my retirement plan.' I am the plan."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REVIEW)
    print(REVIEW)


if __name__ == "__main__":
    main()
