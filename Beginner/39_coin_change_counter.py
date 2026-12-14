"""Work out the fewest coins needed to make an amount of change.

This is the classic coin-change problem. A greedy solution (always take the
biggest coin that fits) is simple and is correct for many real currencies,
but it can fail for unusual coin sets. A dynamic-programming solution is
always optimal, and this script runs both so you can compare them.

Run with:
    python Beginner/39_coin_change_counter.py --amount 2.63
    python Beginner/39_coin_change_counter.py --amount 63 --coins 1 5 10 25
    python Beginner/39_coin_change_counter.py --amount 40 --coins 1 20 25
    python Beginner/39_coin_change_counter.py --test

Only the Python standard library is used.
"""

import argparse
import sys

# UK-style coin set, in the smallest unit (pence), used by default.
DEFAULT_COINS = (1, 2, 5, 10, 20, 50, 100, 200)


def greedy_change(amount, coins):
    """Return {coin: count} using the greedy strategy.

    Greedy is optimal only when every larger coin is a multiple of the coin
    below it (as with 1, 2, 5, 10, ...). It is a good baseline to compare.
    """
    if amount < 0:
        raise ValueError("amount cannot be negative")
    coins = sorted(coins, reverse=True)
    result = {}
    for coin in coins:
        count, amount = divmod(amount, coin)
        if count:
            result[coin] = count
    return result


def optimal_change(amount, coins):
    """Return the fewest coins that sum to amount, as {coin: count}.

    A bottom-up dynamic-programming table: best[i] is the fewest coins needed
    for value i. Each value either has no solution (None) or is built from a
    smaller value plus one coin.
    """
    if amount < 0:
        raise ValueError("amount cannot be negative")
    infinity = float("inf")
    best = [0] + [infinity] * amount
    last_coin = [0] * (amount + 1)

    for value in range(1, amount + 1):
        for coin in coins:
            if coin <= value and best[value - coin] + 1 < best[value]:
                best[value] = best[value - coin] + 1
                last_coin[value] = coin

    if best[amount] == infinity:
        return None

    # Walk the choices backwards to rebuild which coins were used.
    result = {}
    value = amount
    while value > 0:
        coin = last_coin[value]
        result[coin] = result.get(coin, 0) + 1
        value -= coin
    return result


def count_coins(change):
    """Total number of coins in a {coin: count} mapping."""
    return sum(change.values()) if change else 0


def format_change(change):
    """Turn a {coin: count} mapping into a readable string."""
    if not change:
        return "no coins"
    parts = []
    for coin in sorted(change, reverse=True):
        count = change[coin]
        parts.append("{} x {}".format(count, coin))
    return ", ".join(parts)


def run_self_test():
    """Check greedy and optimal solutions against known answers."""
    # With the default 1,2,5,10 system greedy is optimal.
    for amount in (0, 1, 3, 8, 13, 63, 100):
        greedy = greedy_change(amount, DEFAULT_COINS)
        optimal = optimal_change(amount, DEFAULT_COINS)
        assert count_coins(greedy) == count_coins(optimal), amount

    # 63p = 50 + 10 + 2 + 1 (4 coins) under greedy and optimal alike.
    change = optimal_change(63, DEFAULT_COINS)
    assert change == {50: 1, 10: 1, 2: 1, 1: 1}, change

    # The classic counter-example: with coins 1, 20, 25 greedy fails.
    # For 40 the greedy answer is 25 + fifteen 1s, but 20 + 20 is better.
    greedy = greedy_change(40, (1, 20, 25))
    optimal = optimal_change(40, (1, 20, 25))
    assert count_coins(greedy) == 16, greedy       # 25 + 1 x 15
    assert count_coins(optimal) == 2, optimal      # 20 + 20
    assert optimal == {20: 2}

    # Zero needs no coins at all.
    assert optimal_change(0, DEFAULT_COINS) == {}
    assert greedy_change(0, DEFAULT_COINS) == {}

    # An amount that cannot be made returns None.
    assert optimal_change(3, (2,)) is None
    assert optimal_change(8, (5, 3)) == {5: 1, 3: 1}
    assert optimal_change(7, (5, 3)) is None

    # Optimal never uses more coins than greedy when greedy is valid.
    for amount in range(1, 200):
        greedy = greedy_change(amount, (1, 3, 4))
        optimal = optimal_change(amount, (1, 3, 4))
        assert count_coins(optimal) <= count_coins(greedy)

    # The rebuilt solution really adds up to the requested amount.
    for amount in range(1, 150):
        change = optimal_change(amount, (1, 4, 6, 9))
        assert sum(coin * count for coin, count in change.items()) == amount

    # Negative amounts are rejected.
    for function in (greedy_change, optimal_change):
        try:
            function(-1, DEFAULT_COINS)
        except ValueError:
            pass
        else:
            raise AssertionError("expected ValueError for a negative amount")

    print("All self-tests passed (greedy vs optimal, impossible amounts).")


def main():
    parser = argparse.ArgumentParser(
        description="Find the fewest coins needed to make change."
    )
    parser.add_argument(
        "--amount", type=int, default=263,
        help="amount in the smallest unit, e.g. pence (default: 263)"
    )
    parser.add_argument(
        "--coins", type=int, nargs="+", default=list(DEFAULT_COINS),
        help="available coin values in the smallest unit (default: 1 2 5 10 20 50 100 200)"
    )
    parser.add_argument(
        "--test", action="store_true", help="run self-tests and exit"
    )
    args = parser.parse_args()

    if args.test:
        run_self_test()
        return 0

    if args.amount < 0 or any(coin <= 0 for coin in args.coins):
        print("Error: the amount and all coin values must be positive.")
        return 1

    greedy = greedy_change(args.amount, args.coins)
    optimal = optimal_change(args.amount, args.coins)

    print("Amount: {} (coins: {})".format(args.amount, sorted(args.coins)))
    print("\nGreedy:  {}  -> {} coins".format(format_change(greedy), count_coins(greedy)))
    if optimal is None:
        print("Optimal: impossible with these coins")
        return 0

    print("Optimal: {}  -> {} coins".format(format_change(optimal), count_coins(optimal)))
    if count_coins(greedy) > count_coins(optimal):
        print("\nGreedy used {} extra coin(s) -- this coin set needs dynamic programming."
              .format(count_coins(greedy) - count_coins(optimal)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
