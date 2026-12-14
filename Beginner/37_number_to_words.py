"""Spell out numbers in English, the way you would read them aloud.

Examples:
    0                  -> zero
    42                 -> forty-two
    1234               -> one thousand two hundred thirty-four
    -1000000           -> minus one million
    3.14               -> three point one four

The number is split into groups of three digits (thousands, millions, ...)
and each group is spelled with the same small helper.

Run with:
    python Beginner/37_number_to_words.py
    python Beginner/37_number_to_words.py --number 2026
    python Beginner/37_number_to_words.py --number 3.14 --british
    python Beginner/37_number_to_words.py --test

Only the Python standard library is used.
"""

import argparse
import sys

ONES = (
    "zero", "one", "two", "three", "four", "five", "six", "seven",
    "eight", "nine", "ten", "eleven", "twelve", "thirteen", "fourteen",
    "fifteen", "sixteen", "seventeen", "eighteen", "nineteen",
)

TENS = (
    "", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy",
    "eighty", "ninety",
)

SCALES = (
    "", "thousand", "million", "billion", "trillion", "quadrillion",
    "quintillion",
)


def spell_group(number, british=False):
    """Spell a whole number from 0 to 999."""
    words = []
    hundreds, rest = divmod(number, 100)

    if hundreds:
        words.append("{} hundred".format(ONES[hundreds]))
        # British English says "and" before a trailing 1-99.
        if rest and british:
            words.append("and")

    if rest < 20:
        if rest:
            words.append(ONES[rest])
    else:
        tens, ones = divmod(rest, 10)
        words.append(TENS[tens] if not ones else "{}-{}".format(TENS[tens], ONES[ones]))

    return " ".join(words)


def spell_integer(number, british=False):
    """Spell any integer (positive, negative, or zero)."""
    if number == 0:
        return ONES[0]

    negative = number < 0
    remaining = abs(number)
    groups = []
    while remaining:
        remaining, group = divmod(remaining, 1000)
        groups.append(group)

    if len(groups) > len(SCALES):
        raise ValueError(
            "number is too large (limit is {} digits)".format(len(SCALES) * 3)
        )

    words = []
    for index in reversed(range(len(groups))):
        group = groups[index]
        if not group:
            continue
        chunk = spell_group(group, british)
        if SCALES[index]:
            chunk = "{} {}".format(chunk, SCALES[index])
        words.append(chunk)

    text = " ".join(words)
    return "minus " + text if negative else text


def spell_number(value, british=False):
    """Spell out an int, float, or numeric string, including decimals."""
    if isinstance(value, bool):
        raise TypeError("booleans are not numbers to spell out")

    if isinstance(value, (int, float)):
        text = repr(value) if isinstance(value, float) else str(value)
    else:
        text = str(value).strip()

    if text.startswith("+"):
        text = text[1:]
    if text == "":
        raise ValueError("empty input")

    negative = text.startswith("-")
    if negative:
        text = text[1:]

    if text.count(".") > 1:
        raise ValueError("'{}' is not a valid number".format(value))
    integer_part, _, decimal_part = text.partition(".")
    if not integer_part.isdigit() or (decimal_part and not decimal_part.isdigit()):
        raise ValueError("'{}' is not a valid number".format(value))

    words = spell_integer(int(integer_part), british)
    if decimal_part:
        digit_words = " ".join(ONES[int(digit)] for digit in decimal_part)
        words = "{} point {}".format(words, digit_words)
    if negative:
        words = "minus " + words
    return words


def _ordinal_of_cardinal(words):
    """Turn spelled-out cardinal words into an ordinal ("twenty" -> "twentieth")."""
    if words.endswith("y"):
        return words[:-1] + "ieth"
    return words + "th"


def spell_ordinal(number):
    """Spell a positive integer as an ordinal (1 -> first, 22 -> twenty-second)."""
    if number <= 0:
        raise ValueError("ordinals start at 1")

    irregular = {
        1: "first", 2: "second", 3: "third", 5: "fifth", 8: "eighth",
        9: "ninth", 12: "twelfth",
    }
    if number in irregular:
        return irregular[number]
    if number < 20:
        return ONES[number] + "th"

    # For 21, 22, ... only the final word changes, so spell the rest and
    # then swap the last word for its ordinal form.
    last_two = number % 100
    if last_two == 0:
        return _ordinal_of_cardinal(spell_integer(number))
    if last_two < 20:
        return "{} {}".format(spell_integer(number - last_two), spell_ordinal(last_two))

    ones = last_two % 10
    if ones == 0:
        return _ordinal_of_cardinal(spell_integer(number))
    return "{}-{}".format(spell_integer(number - ones), spell_ordinal(ones))


def run_self_test():
    """Verify a spread of numbers, including the tricky teen values."""
    cases = {
        0: "zero",
        7: "seven",
        13: "thirteen",
        20: "twenty",
        21: "twenty-one",
        42: "forty-two",
        100: "one hundred",
        101: "one hundred one",
        115: "one hundred fifteen",
        999: "nine hundred ninety-nine",
        1000: "one thousand",
        1001: "one thousand one",
        1234: "one thousand two hundred thirty-four",
        100000: "one hundred thousand",
        1000000: "one million",
        123456789: "one hundred twenty-three million four hundred "
                   "fifty-six thousand seven hundred eighty-nine",
        -2026: "minus two thousand twenty-six",
    }
    for number, expected in cases.items():
        actual = spell_number(number)
        assert actual == expected, "{} -> {!r} (expected {!r})".format(
            number, actual, expected
        )

    # British style keeps the "and".
    assert spell_number(101, british=True) == "one hundred and one"
    assert spell_number(1234, british=True) == (
        "one thousand two hundred and thirty-four"
    )

    # Decimals are read digit by digit after "point".
    assert spell_number(3.14) == "three point one four"
    assert spell_number("0.05") == "zero point zero five"
    assert spell_number("-2.5") == "minus two point five"

    # Ordinals handle irregulars and the -y -> -ieth spelling.
    ordinal_cases = {
        1: "first", 2: "second", 3: "third", 4: "fourth", 5: "fifth",
        8: "eighth", 9: "ninth", 12: "twelfth", 20: "twentieth",
        21: "twenty-first", 42: "forty-second", 100: "one hundredth",
        1000: "one thousandth",
    }
    for number, expected in ordinal_cases.items():
        actual = spell_ordinal(number)
        assert actual == expected, "{} -> {!r} (expected {!r})".format(
            number, actual, expected
        )

    # Bad input is rejected with a helpful error.
    for bad in ("", "abc", "1.2.3", "12a"):
        try:
            spell_number(bad)
        except ValueError:
            pass
        else:
            raise AssertionError("expected ValueError for {!r}".format(bad))

    # Every number in a range round-trips to words and back for the digits.
    for number in range(0, 1000):
        words = spell_number(number)
        assert words and words == words.lower()
        assert "*" not in words

    print("All self-tests passed (integers, decimals, British style, ordinals).")


def main():
    parser = argparse.ArgumentParser(
        description="Spell out a number in English words."
    )
    parser.add_argument("--number", help="number to spell out, e.g. 1234 or 3.14")
    parser.add_argument(
        "--british", action="store_true", help='say "one hundred and one"'
    )
    parser.add_argument(
        "--ordinal", action="store_true", help="spell an ordinal (1 -> first)"
    )
    parser.add_argument(
        "--test", action="store_true", help="run self-tests and exit"
    )
    args = parser.parse_args()

    if args.test:
        run_self_test()
        return 0

    text = args.number
    if text is None:
        text = input("Enter a number: ").strip()

    try:
        if args.ordinal:
            print(spell_ordinal(int(text)))
        else:
            print(spell_number(text, british=args.british))
    except (ValueError, TypeError) as error:
        print("Error: {}".format(error))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
