#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call — entry for make.fun bounty
u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0.

One short forecast about where ETH trades over the next day:
a brief price call, the thesis behind it, and the level at which
the idea is wrong. Deterministic: prints the same call every run.
"""

CALL = {
    "asset": "ETH",
    "horizon": "Dec 6, 2026 close (next-day call, written Dec 6, ~00:30 WIB)",
    "price_now_usd": 1310,
    "call_usd": 1180,
    "direction": "down — second leg lower",
    "invalidation_usd": 1380,
    "invalidation_rule": "an hourly close above $1,380",
    "first_target_usd": 1250,
}

THESIS = (
    "The bounce is a bull trap. Friday's flush was not just leverage: "
    "US spot ETH ETFs have bled $957M across 14 straight outflow sessions, "
    "and exchange balances rose 230,700 ETH in a day, so real spot supply is "
    "still looking for buyers. $604M of ETH longs were liquidated in 24h "
    "($2.29B market-wide in a single hour, 89% longs), which clears the "
    "leveraged longs but leaves the spot overhang untouched. The post-quantum "
    "cryptography warning from the NSA, CISA and the White House gives "
    "sellers a fresh narrative, and thin Sunday books let one more cascade "
    "run. The crowded call is a bounce to $1,400-$1,480; the sharp money "
    "sells that bounce. First target is the $1,250 psychological level, "
    "then $1,180."
)

WHY_WRONG = (
    "Wrong if an hourly close prints above $1,380: that would mean spot "
    "buyers absorbed the ETF-driven supply and the $1,243 wick was the "
    "bottom after all."
)


def main() -> None:
    print("ETH TOMORROW — SHARPEST PRICE CALL")
    print("==================================")
    print(f"Asset:      {CALL['asset']} (price at writing: ${CALL['price_now_usd']})")
    print(f"Horizon:    {CALL['horizon']}")
    print(f"Call:       ETH ${CALL['call_usd']} — {CALL['direction']}")
    print(f"First stop: ${CALL['first_target_usd']} (psychological level), then ${CALL['call_usd']}")
    print()
    print("Thesis:")
    print(THESIS)
    print()
    print(f"Invalidation: {CALL['invalidation_rule']}.")
    print(WHY_WRONG)


if __name__ == "__main__":
    main()
