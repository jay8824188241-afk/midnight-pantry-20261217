#!/usr/bin/env python3
"""Print a midnight pantry recipe card after checking its own gate."""

import os
import sys

# The card is kept as labelled blocks so a sleepy editor can audit
# that every required part is present before anything is written.
BLOCKS = (
    ("title", "MIDNIGHT SARDINE, TOMATO & CRISP-CRUMB SPAGHETTI"),
    ("serving", "Serves 1 | 12 minutes | one pot, one pan"),
    (
        "ingredients",
        "INGREDIENTS\n"
        "100g spaghetti; 1 tin sardines in oil (90-120g), oil kept\n"
        "1 tbsp tomato paste; 2 sliced garlic cloves (or 1/2 tsp powder)\n"
        "1/2 tsp chilli flakes; 2 tbsp dry breadcrumbs\n"
        "1 tsp lemon juice or vinegar; salt, black pepper",
    ),
    (
        "method",
        "METHOD\n"
        "1. Boil spaghetti in salted water until 1 minute shy of done; save 150ml pasta water.\n"
        "2. Meanwhile, toast crumbs in 1 tbsp sardine oil over medium heat, 2 minutes; tip out.\n"
        "3. Same pan: fry garlic and chilli 30 seconds, then tomato paste 1 minute until brick-red.\n"
        "4. Mash in half the sardines. Add pasta plus 100ml pasta water; toss 1 minute until glossy.\n"
        "5. Fold in rest of sardines in chunks, lemon and pepper. Add splashes of water if dry; salt to taste.",
    ),
    (
        "tip",
        "PRO TIP: Crumbs toasted first in sardine oil pick up its savour; scatter them on at the "
        "table so they stay crisp against the soft, rich sauce.",
    ),
)


def assemble_card(blocks):
    """Join the labelled blocks in their declared order."""
    return "\n".join(text for _label, text in blocks) + "\n"


def audit_card(card):
    """Fail loudly rather than emit a card outside the contest gate."""
    checks = {
        "length 600-950": 600 <= len(card) <= 950,
        "under 1000 cap": len(card) <= 1000,
        "multi-line": card.count("\n") >= 8,
        "has ingredients": "INGREDIENTS" in card,
        "has method": "METHOD" in card,
        "has pro tip": "PRO TIP:" in card,
        "not blank": bool(card.strip()),
    }
    failed = [name for name, ok in checks.items() if not ok]
    if failed:
        raise ValueError("recipe card failed checks: " + ", ".join(failed))
    return card


def destination(argv):
    return argv[1] if len(argv) > 1 else "/output/entry.txt"


def main(argv=None):
    argv = sys.argv if argv is None else argv
    card = audit_card(assemble_card(BLOCKS))
    target = destination(argv)
    parent = os.path.dirname(os.path.abspath(target))
    os.makedirs(parent, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(card)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
