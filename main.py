"""Rapid BTC Call Sprint — one-line Bitcoin call.

The call: BTC reclaims $50,000 within 7 days after the $42,000 low printed
on $65B of panic volume with the Fear & Greed Index at 8, as forced sellers
run dry.

Why this line, and why now (checked against the live market, 5 Dec 2026,
~02:35 UTC): Bitcoin had just crashed below $46,000 to a $42,000 low on
Binance (~$41,700 per CoinDesk) on Friday 4 Dec, down ~16% in 24 hours and
~27% in a week, with $65B of daily volume and Fear & Greed at 8 (extreme
fear). The $42,000 low is a printed fact, not a prediction — so the call
treats it as evidence of a selling climax instead of predicting a flush
that already happened. That is exactly where several of the Hermes
candidates went stale: they predict a flush to $42,000, a sweep of $44,500
stops, or a $41,500 wick, all of which the market had already printed by
the time the entry was built.

The target is believable, not fantasy: $50,000 is ~14% above the ~$44,000
price at build time and still below Friday's ~$53,000 open, so it is a
reclaim of a level the market held hours earlier, not a moonshot. The
timeframe (7 days) and the level ($50,000) are both specific enough to be
checked against the market later, and the reasoning names the mechanism:
forced selling exhausts itself after a volume climax at peak fear.

This line won the 8-candidate round-robin tournament (28 pairs, judged
head-to-head with the competition's own judge brief: on-brief single-line
call, specific level/timeframe, real signal, sharp single sentence, and
believability): UNDEFEATED, 7 wins and 0 losses, beating the runner-up —
the realized-price bearish call to $38,000 (6-1) — and the third-place
$40,000 Deribit put-wall call (5-2) head to head. Full record in
TOURNAMENT.md; all candidates (8 Hermes + 5 local) in CANDIDATES.md and
CANDIDATES-HERMES.md.

Writes the call to entry.txt inside $MAKEFUN_OUTPUT_DIR (or /output).
"""

import os

# Winner of the 8-candidate round-robin (28 pairs): undefeated, 7-0.
CALL = (
    "The $42,000 low printed on $65B panic volume with Fear & Greed at 8 "
    "\u2014 BTC reclaims $50,000 within 7 days as forced sellers run dry."
)

# Competition gate: one line, 1-160 characters, not whitespace only.
MAX_CHARS = 160


def call_text() -> str:
    """Return the call as a single line with no trailing newline."""
    return CALL.strip()


def check_call(text: str) -> None:
    """Refuse anything that would fail the gate: not one line, or too long."""
    if "\n" in text or "\r" in text:
        raise SystemExit("call must be a single line")
    if not text.strip():
        raise SystemExit("call must not be blank")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"call must be at most {MAX_CHARS} characters, got {len(text)}"
        )
    # One sentence, not two wearing a trench coat: no sentence break inside.
    if ". " in text.rstrip("."):
        raise SystemExit("call must be a single sentence")
    if not text.endswith("."):
        raise SystemExit("call must end with a full stop")


def main() -> None:
    text = call_text()
    check_call(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
