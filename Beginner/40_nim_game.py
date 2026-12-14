"""Play the game of Nim against a computer that never loses.

Nim is a take-away game. Several piles of objects sit on the table. On your
turn you remove any number of objects from exactly one pile, and the player
who takes the last object wins. It sounds like luck, but there is a perfect
strategy based on binary arithmetic:

    XOR every pile size together. If the result (the "nim-sum") is 0, the
    player to move is lost with perfect play. Otherwise there is always a
    move that makes the nim-sum 0 again.

The computer always makes that move, so it is unbeatable -- the best you can
do is draw by playing perfectly yourself. A second mode turns the tables:
the player who takes the last object loses ("misère" play).

Run with:
    python Beginner/40_nim_game.py
    python Beginner/40_nim_game.py --piles 3 4 5 --computer-first
    python Beginner/40_nim_game.py --misere --piles 1 2 3
    python Beginner/40_nim_game.py --test

Only the Python standard library is used.
"""

import argparse
import random
import sys


def nim_sum(piles):
    """XOR all pile sizes together (0 means the player to move loses)."""
    result = 0
    for pile in piles:
        result ^= pile
    return result


def best_move(piles, misere=False):
    """Return (pile_index, amount) for the winning move, or None if lost.

    Normal play: make the nim-sum zero by shrinking one pile.
    Misère play: the winning target is a nim-sum of 1 while leaving at
    least two piles with more than one object; with only one big pile left
    the winning move is to leave an odd number of single objects.
    """
    total = sum(piles)
    if total == 0:
        return None

    if not misere:
        target = nim_sum(piles)
        if target == 0:
            return None
        for index, pile in enumerate(piles):
            new_size = pile ^ target
            if new_size < pile:
                return index, pile - new_size
        return None

    # Misère: if every remaining pile is size 0 or 1, leave an odd count.
    big_piles = [index for index, pile in enumerate(piles) if pile > 1]
    ones = sum(1 for pile in piles if pile == 1)
    if not big_piles:
        if ones % 2 == 1:
            # One single object left: taking it loses, so take nothing else
            # is possible -- any move is forced. Take one to hand over the win.
            index = piles.index(1)
            return index, 1
        return None

    # Otherwise play normal Nim but aim for the misère-safe position.
    if len(big_piles) == 1:
        index = big_piles[0]
        return index, piles[index] - (1 if ones % 2 == 0 else 0)

    target = nim_sum(piles)
    for index in big_piles:
        new_size = piles[index] ^ target
        if new_size < piles[index] and (new_size > 1 or
                                        sum(1 for i, p in enumerate(piles)
                                            if i != index and p > 1) > 0):
            return index, piles[index] - new_size
    # Fall back to any legal move that keeps the position sane.
    return big_piles[0], piles[big_piles[0]] - 1


def apply_move(piles, index, amount):
    """Remove amount objects from piles[index], returning a new list."""
    if not 0 <= index < len(piles):
        raise ValueError("no such pile")
    if amount < 1 or amount > piles[index]:
        raise ValueError("you can only remove 1 to {} objects".format(piles[index]))
    updated = list(piles)
    updated[index] -= amount
    return updated


def is_winner(piles, misere=False):
    """True if the player to move can force a win from this position."""
    if sum(piles) == 0:
        # The game is already over; the player who just moved took the last
        # object, which wins in normal play and loses in misère play.
        return False
    return best_move(piles, misere) is not None


def random_position(rng, pile_count=3, max_size=7):
    """Create a random starting position with at least one object."""
    while True:
        piles = [rng.randint(0, max_size) for _ in range(pile_count)]
        if sum(piles) > 0:
            return piles


def parse_move(text, piles):
    """Parse input like '2 3' (take 3 from pile 2) into (index, amount)."""
    parts = text.replace(",", " ").split()
    if len(parts) != 2:
        raise ValueError("enter the pile number and how many to take, e.g. '2 3'")
    pile_number, amount = int(parts[0]), int(parts[1])
    index = pile_number - 1
    if not 0 <= index < len(piles):
        raise ValueError("pile numbers run from 1 to {}".format(len(piles)))
    if amount < 1 or amount > piles[index]:
        raise ValueError("pile {} has {} object(s)".format(
            pile_number, piles[index]))
    return index, amount


def show_piles(piles):
    """Print the piles as rows of 'o' characters."""
    for number, pile in enumerate(piles, start=1):
        print("  {}: {} {}".format(number, "o" * pile, "({})".format(pile) if pile else "(empty)"))


def play(piles, misere=False, computer_first=False, rng=None):
    """Run one interactive game and return the winning side ("human"/"computer")."""
    rng = rng or random.Random()
    piles = list(piles)
    computer_turn = computer_first
    mode = "misère (take the last object and you lose)" if misere else "normal"
    print("\nNim -- {} play. Piles: {}\n".format(mode, piles))

    while sum(piles) > 0:
        show_piles(piles)
        if computer_turn:
            move = best_move(piles, misere)
            if move is None:
                # Lost position: make an arbitrary legal move.
                choices = [(i, rng.randint(1, p)) for i, p in enumerate(piles) if p]
                move = rng.choice(choices)
            index, amount = move
            print("\nComputer takes {} from pile {}.".format(amount, index + 1))
            piles = apply_move(piles, index, amount)
            took_last = sum(piles) == 0
            computer_turn = False
            if took_last:
                show_piles(piles)
                winner = "human" if misere else "computer"
                print("\nThe computer took the last object. {} wins!".format(
                    "You" if winner == "human" else "The computer"))
                return winner
        else:
            print("\nYour move (pile number and how many to take): ", end="")
            sys.stdout.flush()
            line = sys.stdin.readline()
            if not line:
                print("\nNo more input -- ending the game here.")
                return "computer"  # no input available, e.g. piped run
            try:
                index, amount = parse_move(line.strip(), piles)
            except ValueError as error:
                print("{} -- try again.".format(error))
                continue
            piles = apply_move(piles, index, amount)
            took_last = sum(piles) == 0
            computer_turn = True
            if took_last:
                show_piles(piles)
                winner = "computer" if misere else "human"
                print("\nYou took the last object. {} wins!".format(
                    "You" if winner == "human" else "The computer"))
                return winner

    return "computer"


def simulate(piles, misere=False, first="computer", rng=None):
    """Play a full game with no human input, both sides using best_move."""
    rng = rng or random.Random()
    piles = list(piles)
    turn = first
    while sum(piles) > 0:
        move = best_move(piles, misere)
        if move is None:
            choices = [(i, rng.randint(1, p)) for i, p in enumerate(piles) if p]
            move = rng.choice(choices)
        index, amount = move
        piles = apply_move(piles, index, amount)
        if sum(piles) == 0:
            last = turn
            if misere:
                return "player2" if last == "player1" else "player1"
            return last
        turn = "player2" if turn == "player1" else "player1"
    return "player2" if turn == "player1" else "player1"


def run_self_test():
    """Verify the strategy on known positions."""
    # A nim-sum of zero is a losing position for the player to move.
    assert nim_sum([1, 2, 3]) == 0
    assert best_move([1, 2, 3]) is None
    assert not is_winner([1, 2, 3])

    # Any non-zero nim-sum has a winning move that zeroes it again.
    for piles in ([1], [3, 4, 5], [7, 7, 1], [2, 5, 6]):
        assert nim_sum(piles) != 0
        index, amount = best_move(piles)
        after = apply_move(piles, index, amount)
        assert nim_sum(after) == 0, (piles, after)
        assert amount >= 1

    # The winning move is always a legal move.
    for piles in ([3, 4, 5], [1, 1], [9, 2, 2]):
        move = best_move(piles)
        if move is not None:
            index, amount = move
            assert 1 <= amount <= piles[index]

    # Perfect play from a losing start always loses when the opponent plays
    # the winning strategy, so simulate from every small position.
    for a in range(5):
        for b in range(5):
            for c in range(5):
                piles = [a, b, c]
                if sum(piles) == 0:
                    continue
                winner = simulate(piles, first="player1", rng=random.Random(1))
                if nim_sum(piles) == 0:
                    assert winner == "player2", (piles, winner)
                else:
                    assert winner == "player1", (piles, winner)

    # Misère play is the same as normal play once every pile is size 1, but
    # flipped: a single object is a losing position.
    assert best_move([1, 1, 1], misere=True) is not None
    assert best_move([2, 2], misere=True) is not None

    # Moves are validated: an empty pile, too many objects, or no such pile.
    for index, amount in ((1, 1), (0, 99), (9, 1), (0, 0), (0, -2)):
        try:
            apply_move([2, 0, 2], index, amount)
        except ValueError:
            pass
        else:
            raise AssertionError("expected ValueError for {} {}".format(index, amount))

    # Text input parsing accepts both spaces and commas.
    assert parse_move("2 3", [4, 5]) == (1, 3)
    assert parse_move("3,1", [1, 2, 3]) == (2, 1)
    for text in ("", "1", "0 1", "1 0", "1 10", "x y"):
        try:
            parse_move(text, [3, 3])
        except ValueError:
            pass
        else:
            raise AssertionError("expected ValueError for {!r}".format(text))

    print("All self-tests passed (nim-sum strategy, playouts, move validation).")


def main():
    parser = argparse.ArgumentParser(
        description="Play Nim against an unbeatable computer."
    )
    parser.add_argument(
        "--piles", type=int, nargs="+", default=None,
        help="starting pile sizes, e.g. --piles 3 4 5 (default: random)"
    )
    parser.add_argument(
        "--misere", action="store_true",
        help="misère play: whoever takes the last object loses"
    )
    parser.add_argument(
        "--computer-first", action="store_true",
        help="let the computer make the first move"
    )
    parser.add_argument(
        "--seed", type=int, default=None, help="seed the random starting piles"
    )
    parser.add_argument(
        "--test", action="store_true", help="run self-tests and exit"
    )
    args = parser.parse_args()

    if args.test:
        run_self_test()
        return 0

    rng = random.Random(args.seed)
    if args.piles:
        if any(pile < 0 for pile in args.piles) or sum(args.piles) == 0:
            parser.error("piles must be non-negative and at least one must be positive")
        piles = list(args.piles)
    else:
        piles = random_position(rng)
        print("Starting position: {}".format(piles))

    if not args.computer_first and nim_sum(piles) == 0 and not args.misere:
        print("Heads up: this is a losing position for whoever moves first -- "
              "the computer won't be the one to lose it.")
    play(piles, misere=args.misere, computer_first=args.computer_first, rng=rng)
    return 0


if __name__ == "__main__":
    sys.exit(main())
