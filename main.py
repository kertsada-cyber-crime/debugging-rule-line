"""Write the one-sentence debugging rule to /output/entry.txt."""

import os

RULE = (
    "When a call returns success but the result is wrong, stop trusting "
    "the status code and print the actual value the function received, "
    "returned, and wrote \u2014 the lie is in one of those three."
)


def main() -> None:
    # Gate: entry must be 1-200 UTF-8 chars, a single sentence, not blank.
    assert 1 <= len(RULE) <= 200, f"rule is {len(RULE)} chars"
    assert RULE.strip() and RULE.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RULE)


if __name__ == "__main__":
    main()
