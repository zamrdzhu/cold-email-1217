"""The Cold-Email Subject Line Formula — formula + filled example to /output/entry.txt."""
import os

ENTRY = (
    "Formula: [specific flaw you spotted] at [company]; [proof you fixed it "
    "elsewhere] \u2014 [tiny ask]? Example: \"3 broken links on Acme's pricing "
    "page; we fixed Shopify's in a day \u2014 want the list?\""
)
MAX_CHARS = 280
MAX_WORDS = 40
# Three slots only: a flaw anyone can verify, proof it is fixable fast, and
# an ask so small ("want the list?") that replying costs the reader nothing.


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert len(ENTRY.split()) < MAX_WORDS, len(ENTRY.split())
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
