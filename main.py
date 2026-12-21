"""Houseplant Given Up — a last-will one-liner for make.fun."""

import os

# This plant is done negotiating with the watering can.
LAST_WILL_AND_TESTAMENT = (
    "Water me or don't — I've already written my will, and the cactus "
    "gets the windowsill and all my unresolved issues."
)
MIN_CHARS = 1
MAX_CHARS = 160
DESTINATION = "/output/entry.txt"
HEIRS_AND_EVIDENCE = ("Water me", "will", "cactus", "windowsill")


class WiltingError(RuntimeError):
    """Raised when the farewell line breaks the contest rules."""


def inspect_the_farewell(text: str) -> int:
    length = len(text)
    if not MIN_CHARS <= length <= MAX_CHARS:
        raise WiltingError(f"Farewell is {length} chars; allowed {MIN_CHARS}-{MAX_CHARS}.")
    for token in HEIRS_AND_EVIDENCE:
        if token not in text:
            raise WiltingError(f"The will forgot to mention: {token!r}")
    if "—" not in text:
        raise WiltingError("The dramatic pause (em dash) has gone missing.")
    return length


def plant_the_entry() -> tuple[str, int]:
    # Explicit guard (not an assert) so validation survives `python3 -O`.
    if "\n" in LAST_WILL_AND_TESTAMENT or LAST_WILL_AND_TESTAMENT != LAST_WILL_AND_TESTAMENT.strip():
        raise WiltingError("One trimmed line only — no sprawling across the sill.")
    count = inspect_the_farewell(LAST_WILL_AND_TESTAMENT)
    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8") as handle:
        handle.write(LAST_WILL_AND_TESTAMENT)
    return LAST_WILL_AND_TESTAMENT, count


if __name__ == "__main__":
    farewell, total = plant_the_entry()
    print(farewell)
    print(f"[{total} chars -> {DESTINATION}]")
