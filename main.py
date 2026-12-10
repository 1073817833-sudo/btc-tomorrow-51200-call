"""BTC Tomorrow entry: one exact BTC/USD call for tomorrow.

The call itself is stored in CALL and printed (and written) verbatim:

    BTC closes tomorrow at $51,200 as post-Fed-hike short covering
    drives it into the $51,570 realized-price wall.

Why this call: BTC trades near $50,000 on Dec 10, 2026, after
reclaiming $50,000 the morning after the Federal Reserve raised rates
25bp to 4.25% on Dec 9; it was near $50,900 just before the decision,
dipped to about $49,400, then climbed back. The next resistance sits
near $50,680 and the realized price -- the average on-chain cost basis
-- is $51,570. A post-hike short-covering move carries price toward
that wall, and $51,200 sits just under it: one sentence, one exact
level, one catalyst, one mechanism.

Running this program writes the call to entry.txt under /output
(or under $MAKEFUN_OUTPUT_DIR when that is set) and prints it.
"""

import os
import re

CALL = (
    "BTC closes tomorrow at $51,200 as post-Fed-hike short covering "
    "drives it into the $51,570 realized-price wall."
)

# Reference price at writing time (BTC near $50,000 on Dec 10, 2026):
# the named close must sit within 20% of it, so a typo'd level fails
# loudly instead of being submitted.
REFERENCE_PRICE = 50000.0


def check_call(call):
    """Enforce the competition's shape rules before anything is written."""
    if not 1 <= len(call) <= 160:
        raise ValueError("call must be 1 to 160 characters")
    if call != call.strip() or not call.strip():
        raise ValueError("call must not be only whitespace")
    if call[-1] != ".":
        raise ValueError("call must end with a full stop")
    if "$" not in call or "tomorrow" not in call:
        raise ValueError("call must name an exact price and the day")
    match = re.search(r"\$(\d+),(\d{3})\b", call)
    if not match:
        raise ValueError("call must name an exact price with cents")
    price = float(match.group(1) + match.group(2))
    if abs(price - REFERENCE_PRICE) > 0.20 * REFERENCE_PRICE:
        raise ValueError("call price is implausibly far from the reference")
    return call


def main():
    call = check_call(CALL)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(call)
    os.chmod(target, 0o644)
    print(call)
    print("wrote", target, f"({len(call)} characters)")


if __name__ == "__main__":
    main()
