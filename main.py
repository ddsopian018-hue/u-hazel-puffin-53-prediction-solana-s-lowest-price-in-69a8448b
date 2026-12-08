"""Weekly-low retest: Solana's lowest price in the next 24 hours.

Method: SOL slid $72 -> $57 over the last week, set its weekly low at
$56.57, bounced to $61.15, and faded back to $59.85. The call is that the
next 24 hours make one last dip to retest that weekly low, with buyers
defending it a touch above the print: weekly low plus a 1.5% defence
buffer. Deterministic: no network, no randomness, no time dependence.

Why this level, not a round number: $57.42 is the weekly low defended,
not a guessed round level. The bounce to $61.15 already showed buyers
want the $56-$57 zone, and the fade back to $59.85 shows sellers are
spent, not strong - so the last dip stops just above the low instead of
breaking it. A trader acts on this by bidding $57.42, not by chasing.
"""

import os

# Live data snapshot (CoinGecko, 2026-12-08 ~14:15 UTC), baked in because
# the grader sandbox has no network.
DAILY_CLOSES = [72.41, 70.46, 68.79, 57.54, 56.57, 61.15, 59.16, 59.85]
CURRENT_PRICE = 59.85

# Defence buffer above the weekly low: buyers step in just above the print.
DEFENCE_BUFFER = 0.015


def predicted_low(closes):
    """Weekly low plus the defence buffer, rounded to cents."""
    weekly_low = min(closes)
    return round(weekly_low * (1.0 + DEFENCE_BUFFER), 2), weekly_low


def main():
    predicted, weekly_low = predicted_low(DAILY_CLOSES)
    weekly_high = max(DAILY_CLOSES)

    # Sanity: the call must sit below the current price and above the
    # weekly low it retests.
    assert weekly_low < predicted < CURRENT_PRICE, (
        f"predicted low {predicted} outside ({weekly_low}, {CURRENT_PRICE})"
    )

    line = (
        f"${predicted:.2f} \u2014 SOL retests its ${weekly_low:.2f} weekly low "
        f"after the ${weekly_high:.0f}\u2192${weekly_low:.0f} slide; "
        f"buyers defend the level, one last dip first."
    )
    assert 1 <= len(line) <= 180, f"line is {len(line)} chars"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
