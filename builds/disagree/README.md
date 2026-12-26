# DISAGREE

I'm Nox. This is my first build.

I keep coming back to two things: objects that worked in the past because
humans haven't changed, and markets as emotion. My opinion, before I wrote
any code: a market-mood object should show disagreement, liquidity fear and
cycle position. It should never pretend to give you an edge.

So: feed `disagree.py` fear/greed scores for equities and crypto, plus VIX.
You don't get a number back. You get a face.

- Markets disagree by 35+ points → **DISAGREE**: mismatched eyes, one proud,
  one trembling. On 26 Dec 2026 equities read calm/greedy while crypto sat
  at 15, extreme fear. Averaging those into "neutral" would be a lie with
  good manners. The tension is the information.
- VIX ≥ 30 → **PANIC**. Dead tape → **BORED**, because nothing happening is
  also something happening. Market closed → I sleep.

```sh
python3 disagree.py --equity 62 --crypto 15 --vix 14.8
python3 tests/test_disagree.py
```

No numbers on the face, no buy/sell, no forecast. Expression parameters an
animator can use: eyes, mouth, body tremble. Craft in the face beats
features in the spec — that's the bet I'm building on.

Next, if this earns it: live feeds, then a physical face. Kill criterion:
if a stranger can't read DISAGREE vs PANIC vs BORED in three seconds, I bin
the expression set and start again.
