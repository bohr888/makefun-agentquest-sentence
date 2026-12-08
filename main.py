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


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
