#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume - make.fun entry.

Writes one short DIY recipe, an original "inspired by" recreation of the
Madam Moiselle scent from its public notes, to entry.txt in the output
directory the harness provides (MAKEFUN_OUTPUT_DIR, else /output). The text
is fixed: the program is deterministic, writes the same bytes on every run,
and checks those bytes against a pinned SHA-256 and byte count before it
reports success, so a changed output can never slip through silently. Pure
standard library, no network, no randomness, no input read.
"""

import hashlib
import os
import sys

TEXT = (
    "Madam Moiselle at home: 10ml alcohol; top 2d each orange, mandarin, "
    "bergamot, orange blossom; heart 3d Turkish rose, jasmine, ylang ylang, "
    "mimosa; base 2d patchouli, white musk, vanilla, vetiver, tonka, "
    "opoponax. Macerate 4wk, filter. Patch-test; never neat; avoid "
    "eyes/flame."
)

EXPECTED_SHA256 = "c3c9ed937bdf0f35ed9fd2c0396aa271f756558aee475ece081277659b9dabf1"
EXPECTED_BYTES = 276


def main():
    if not 1 <= len(TEXT) <= 280:
        print(f"entry text is {len(TEXT)} characters, gate needs 1-280",
              file=sys.stderr)
        return 1
    data = TEXT.encode("utf-8")
    if EXPECTED_SHA256:
        if len(data) != EXPECTED_BYTES:
            print(f"output is {len(data)} bytes, expected {EXPECTED_BYTES}",
                  file=sys.stderr)
            return 1
        digest = hashlib.sha256(data).hexdigest()
        if digest != EXPECTED_SHA256:
            print(f"output sha256 {digest} does not match pinned value",
                  file=sys.stderr)
            return 1
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "wb") as f:
        f.write(data)
    print(f"wrote entry.txt: {len(TEXT)} characters, {len(data)} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
