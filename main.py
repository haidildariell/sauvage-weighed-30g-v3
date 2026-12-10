#!/usr/bin/env python3
"""Sauvage at home: one weighed DIY recipe, written to /output/entry.txt."""

import os

ENTRY = (
    "WEIGH on a 0.01 g scale into a tared amber bottle. "
    "TOP: Calabrian bergamot FCF 1.62 g. "
    "HEART: Sichuan pepper tincture 0.43 g, lavender 40/42 0.86 g, star anise 0.22 g. "
    "BASE: ambroxan 20% solution 2.11 g, vanilla CO2 extract 0.16 g. "
    "Concentrate = 5.40 g. "
    "MIX base first, then pepper, anise and lavender, bergamot last; swirl 1 minute until clear. "
    "MACERATE sealed 14 days cool and dark, shaking daily week one. "
    "DILUTE with 24.60 g perfumer's alcohol (95%) = 30.00 g at exactly 18% eau de parfum; "
    "rest 14 more days (4 weeks total). "
    "Blotter-test at day 7 and 14 after dilution: bright bergamot-pepper opening, "
    "aromatic lavender heart, dry ambroxan-vanilla trail. "
    "SAFETY: patch test inner forearm, wait 24 hours; flammable alcohol, keep from flames; "
    "ventilate while mixing; store upright in amber glass, cool and dark, away from children."
)

# Ingredient amounts in integer centigrams (0.01 g units), in recipe order.
INGREDIENTS = (
    ("Calabrian bergamot FCF", 162),
    ("Sichuan pepper tincture", 43),
    ("lavender 40/42", 86),
    ("star anise", 22),
    ("ambroxan 20% solution", 211),
    ("vanilla CO2 extract", 16),
)
CONCENTRATE_CENTIGRAMS = 540  # 5.40 g
OUTPUT_PATH = "/output/entry.txt"


def concentrate_total():
    return sum(amount for _name, amount in INGREDIENTS)


def validate():
    total = concentrate_total()
    assert total == CONCENTRATE_CENTIGRAMS, (
        f"concentrate must sum to 540 centigrams (5.40 g), got {total}"
    )
    assert 1 <= len(ENTRY) <= 1000, f"entry length must be 1-1000 chars, got {len(ENTRY)}"


def write_entry():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


def main():
    validate()
    write_entry()
    print(len(ENTRY))


if __name__ == "__main__":
    main()
