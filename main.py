#!/usr/bin/env python3
"""A structural hazard has been demolished, crumbs and all."""
import os

EXCUSE = (
    "I didn't eat the last cookie. I demolished a structural hazard; "
    "the crumbs in my beard are evidence for the inquiry."
)


def plead() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    assert 0 < len(EXCUSE) <= 120
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    plead()
