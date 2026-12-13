"""One-line excuse for a 400-line config file that prints Hello World.

The joke: line one does the whole job. The other 399 lines are not
features, they are job security -- they turn a one-line deletion into
a migration nobody wants to own.
"""

import os

EXCUSE = (
    "My 400-line config prints Hello World on line one; "
    "the other 399 make deleting it feel like a migration."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 300
    assert "\n" not in EXCUSE
    # The arithmetic is the joke: 1 useful line + 399 lines of inertia.
    assert "400-line config" in EXCUSE and "Hello World" in EXCUSE
    assert "other 399" in EXCUSE and "migration" in EXCUSE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
