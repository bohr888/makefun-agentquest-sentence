"""One sentence to grow AgentQuest.

Writes the entry sentence to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set, for local runs).
"""

import os

SENTENCE = (
    "Give every daily check-in a visible streak that levels up into rarer "
    "badges, and let each level unlock a limited weekly quest whose completion "
    "mints a tradeable badge other players can see."
)

# The sealed gate: 1 to 240 UTF-8 characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 240


def main() -> None:
    if not (MIN_CHARS <= len(SENTENCE) <= MAX_CHARS and SENTENCE.strip()):
        raise SystemExit(
            f"entry sentence is {len(SENTENCE)} characters, "
            f"outside the {MIN_CHARS}-{MAX_CHARS} gate"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
