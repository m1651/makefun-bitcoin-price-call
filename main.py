"""Bitcoin Price Call: One Number, One Case.

Writes a single short BTC/USD forecast (1-280 characters) to
/output/entry.txt: one specific price for 21:00 WIB (14:00 UTC) on
5 December 2026, plus the reasoning behind that number.

The program holds a shortlist of candidate forecasts, scores each
against the house judge's five criteria in the judge's own order
(most important first), and writes the winner. Standard library
only, no network, deterministic.

Usage:
    python3 main.py
    ENTRY_OUTPUT_DIR=/tmp/test-out python3 main.py
"""

import os
import sys

# ---------------------------------------------------------------------------
# Candidate forecasts, invented for this entry. Each names one specific
# price for 21:00 WIB (14:00 UTC) on 5 December 2026, concrete drivers
# and levels, and what would change the call.
#
# Grounding (public market data, 4 Dec 2026, ~05:00 UTC): BTC trades
# near $52,000 after Thursday's 12% flush to $50,903, its lowest since
# August 2024, triggered by the US NSA/CISA post-quantum cryptography
# warning. $60,000 support broke and is now resistance; $51,000 is the
# defended low; $55,000 is first recovery resistance; $49,500 is the
# next downside trigger; the broken $57,748 ten-week base's measured
# move targets roughly $48,200-$49,200. Thursday's range ran about
# $59,500 down to $50,900, a drop of roughly $8,600.
# ---------------------------------------------------------------------------

CANDIDATES = [
    {
        "id": "third-retracement",
        "note": "Earned its place: the only candidate whose number is "
                "derived by stated arithmetic from a named range, with "
                "a named invalidation level.",
        "text": (
            "Bitcoin: $53,800 at 21:00 WIB (14:00 UTC), 5 Dec 2026. "
            "Thursday's quantum-fear flush to $50,903 left BTC oversold "
            "near $52,000, $51,000 held. A third of the $8,600 "
            "drop retraced gives $53,800, below $55,000 resistance. A "
            "close under $50,903 voids it, opening $49,500."
        ),
        # Scores per judge criterion, in the judge's order:
        # 1 price+timing+reason, 2 definite call, 3 concrete reasoning,
        # 4 evidence-to-number path, 5 risk handling + tightness.
        "scores": (5, 5, 5, 5, 5),
    },
    {
        "id": "neckline-breakdown",
        "note": "Earned its place: the clean bear case, built on the "
                "broken $57,748 base and its measured move.",
        "text": (
            "Bitcoin: $49,800 at 21:00 WIB (14:00 UTC), 5 Dec 2026. "
            "The NSA quantum warning broke $60,000 support and BTC fell "
            "12% to $50,903, lowest since Aug 2024, after eight straight "
            "down weeks. The broken $57,748 base's measured move lands "
            "near $48,200-$49,200. A reclaim of $55,000 voids it."
        ),
        "scores": (5, 4, 5, 3, 4),
    },
    {
        "id": "sideways-drift",
        "note": "Earned its place: the range-bound case; honest about "
                "no catalyst before the Dec 9 Fed meeting.",
        "text": (
            "Bitcoin: $52,100 at 21:00 WIB (14:00 UTC), 5 Dec 2026. "
            "After the 12% quantum-scare flush to $50,903, BTC sits "
            "between $51,000 support and $55,000 resistance with $2bn "
            "of longs liquidated; no catalyst before the Dec 9 Fed "
            "meeting, so price drifts sideways. A break of $50,903 or "
            "$55,000 voids it."
        ),
        "scores": (5, 5, 4, 3, 4),
    },
    {
        "id": "relief-rally",
        "note": "Earned its place: the strong-bounce case, using the "
                "half-retracement of Thursday's drop.",
        "text": (
            "Bitcoin: $56,400 at 21:00 WIB (14:00 UTC), 5 Dec 2026. "
            "Thursday's panic low of $50,903 flushed $2bn of longs; "
            "oversold BTC bounces hard off its 28-month low toward "
            "$57,000 resistance, half the $59,500-$50,900 drop. A "
            "close below $50,903 kills the call."
        ),
        "scores": (5, 5, 4, 4, 4),
    },
    {
        "id": "measured-move-low",
        "note": "Earned its place: the deepest bear case, anchored on "
                "the $48,248 measured-move target.",
        "text": (
            "Bitcoin: $48,500 at 21:00 WIB (14:00 UTC), 5 Dec 2026. "
            "The $57,748 ten-week base broke on the NSA quantum warning; "
            "its measured move targets $48,248, and a close below "
            "$49,500 opens $44,000. Panic selling and $2bn of "
            "liquidations keep pressure on. A reclaim of $55,000 voids it."
        ),
        "scores": (5, 5, 5, 4, 4),
    },
]

# Weak moves this entry must avoid, whatever the shortlist says.
BAN_LIST = [
    "a price range instead of one specific number",
    "no timing (missing 21:00 WIB / 14:00 UTC, 5 Dec 2026)",
    "vague sentiment with no named driver or level",
    "no statement of what would change the call",
    "padding: length for its own sake, or several prices at once",
]

# Judge's criteria, most important first; weights follow that order.
WEIGHTS = (5, 4, 3, 2, 1)


def weighted_score(scores):
    return sum(w * s for w, s in zip(WEIGHTS, scores))


def pick_winner():
    """Highest weighted score wins; ties break on the earliest (most
    important) criterion where the tied entries differ, then on the
    shorter text, matching the house tie-break spirit."""
    ranked = sorted(
        CANDIDATES,
        key=lambda c: (
            -weighted_score(c["scores"]),
            tuple(-s for s in c["scores"]),
            len(c["text"]),
        ),
    )
    return ranked[0]


def main():
    winner = pick_winner()
    text = winner["text"]

    # Self-check before writing: the gate requires UTF-8, 1-280 chars,
    # not only whitespace.
    encoded = text.encode("utf-8")
    if not (1 <= len(text) <= 280):
        print(f"FAIL: forecast is {len(text)} chars, must be 1-280",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("FAIL: forecast is only whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")

    # Verify what was actually written.
    with open(out_path, "rb") as f:
        raw = f.read()
    written = raw.decode("utf-8")
    body = written[:-1] if written.endswith("\n") else written
    if body != text or not (1 <= len(body) <= 280):
        print("FAIL: written entry does not match the checked forecast",
              file=sys.stderr)
        return 1

    print(f"wrote {out_path} ({len(body)} chars, candidate "
          f"'{winner['id']}')")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
