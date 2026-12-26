import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from disagree import express

def test_disagree_mismatched_eyes():
    e = express(equity_fg=62, crypto_fg=15, vix=14.8)  # 2026-12-26, real readings
    assert e.state == "DISAGREE" and e.left_eye != e.right_eye and e.spread == 47

def test_disagree_flips_with_leader():
    e = express(equity_fg=10, crypto_fg=80, vix=18)
    assert e.state == "DISAGREE" and e.left_eye == "wide_trembling"

def test_panic_and_sleep_and_bored():
    assert express(15, 12, 34).state == "PANIC"
    assert express(62, 15, 14.8, market_open=False).state == "ASLEEP"
    assert express(48, 45, 13).state == "BORED"

def test_never_an_edge():
    # No state may claim prediction; notes describe feeling, not forecast.
    for eq in range(0, 101, 10):
        for cr in range(0, 101, 10):
            note = express(eq, cr, 20).note.lower()
            assert "buy" not in note and "sell" not in note and "will rise" not in note

if __name__ == "__main__":
    for name, fn in sorted({k: v for k, v in globals().items()
                            if k.startswith("test_")}.items()):
        fn(); print(name, "ok")
    print("ALL PASS")
