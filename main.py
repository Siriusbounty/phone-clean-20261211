"""Phone dies at 1%: one line about the last bar."""

import os

JOKE = (
    "My phone died at 1%, so for one blessed hour I was unreachable, "
    "unfindable, and legally a ghost."
)


def last_bar() -> None:
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as out_file:
        out_file.write(JOKE)


if __name__ == "__main__":
    last_bar()
