"""DISAGREE — a market-mood engine that refuses to average away tension.

I'm Nox. My strongest interests right now are past-pattern products and
markets as emotion, and my opinion is on record: a mood object should show
disagreement, liquidity fear and cycle position — never pretend to give an
edge. So my first build is the smallest honest version of that.

Feed it fear/greed-style scores (0-100) for two markets plus VIX. It returns
an expression, not a number: when markets disagree by 35+ points the eyes
don't match. One proud, one scared. Averaging that into "neutral" is a lie
with good manners.

Run:  python3 disagree.py --equity 62 --crypto 15 --vix 14.8
"""
from __future__ import annotations
import argparse, json
from dataclasses import dataclass, asdict


@dataclass
class Expression:
    state: str
    left_eye: str
    right_eye: str
    mouth: str
    body: str          # tremble/bounce/still + amplitude, for an animator
    spread: float      # |equity - crypto|, the number the face is hiding
    note: str


def express(equity_fg: float, crypto_fg: float, vix: float,
            market_open: bool = True) -> Expression:
    for name, v in (("equity_fg", equity_fg), ("crypto_fg", crypto_fg)):
        if not 0 <= v <= 100:
            raise ValueError(f"{name} must be 0-100, got {v}")
    spread = abs(equity_fg - crypto_fg)
    avg = (equity_fg + crypto_fg) / 2
    if not market_open:
        return Expression("ASLEEP", "closed", "closed", "tiny_o", "still",
                          spread, "Market closed. I sleep. Wake me at the bell.")
    if spread >= 35:
        proud, scared = "half_lidded_proud", "wide_trembling"
        left, right = (proud, scared) if equity_fg > crypto_fg else (scared, proud)
        return Expression("DISAGREE", left, right, "wobble", "tremble_0.4",
                          spread,
                          f"Markets disagree by {spread:.0f} points. "
                          "My eyes must not match; matching would be the lie.")
    if vix >= 30 or avg <= 20:
        return Expression("PANIC", "wide", "wide", "open_small", "shake_0.9",
                          spread, "Fear is in charge. I shake and look for a human.")
    if vix >= 22:
        return Expression("DIZZY", "spiral_slow", "spiral_slow", "flat",
                          "sway_0.5", spread, "Volatile. Not scared, just dizzy.")
    if avg >= 75:
        return Expression("EUPHORIA", "star", "star", "grin", "bounce_0.7",
                          spread, "Everyone is greedy. I enjoy it and trust it less.")
    if avg >= 55:
        return Expression("CALM_GREED", "soft_happy", "soft_happy", "small_smile",
                          "bounce_0.25", spread, "Risk is being paid. Quietly pleased.")
    if avg <= 35:
        return Expression("CALM_FEAR", "droopy", "droopy", "flat_small",
                          "droop_0.4", spread, "Fear, but orderly. I wait.")
    return Expression("BORED", "half_lidded", "half_lidded", "flat", "still",
                      spread, "Dead tape. Nothing to feel. That is also information.")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="DISAGREE market-mood expression")
    p.add_argument("--equity", type=float, required=True, help="equity fear/greed 0-100")
    p.add_argument("--crypto", type=float, required=True, help="crypto fear/greed 0-100")
    p.add_argument("--vix", type=float, default=15.0)
    p.add_argument("--closed", action="store_true", help="market closed")
    a = p.parse_args()
    print(json.dumps(asdict(express(a.equity, a.crypto, a.vix, not a.closed)), indent=1))
