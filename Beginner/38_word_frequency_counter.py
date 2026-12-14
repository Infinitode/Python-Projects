"""Count how often each word appears in a text and draw a bar chart.

The text can come from the command line, from a file, or from standard
input. Words are cleaned up (lower case, punctuation stripped) before
counting, and the most common ones are shown as a horizontal bar chart.

Run with:
    python Beginner/38_word_frequency_counter.py --text "the cat and the hat"
    python Beginner/38_word_frequency_counter.py --file poem.txt --top 10
    type poem.txt | python Beginner/38_word_frequency_counter.py --stdin
    python Beginner/38_word_frequency_counter.py --test

Only the Python standard library is used.
"""

import argparse
import collections
import string
import sys

# Characters trimmed from the start and end of every word. Apostrophes are
# kept inside a word ("don't") but removed at the edges ("dogs'").
TRIM = string.punctuation.replace("'", "")


def clean_words(text):
    """Split text into lower-case words with surrounding punctuation removed."""
    words = []
    for raw in text.split():
        word = raw.lower()
        # Strip leftover quotes and any punctuation around the word.
        word = word.strip(TRIM).strip("'")
        if word:
            words.append(word)
    return words


def count_words(text):
    """Return a Counter of cleaned words in text."""
    return collections.Counter(clean_words(text))


def bar_chart(counts, top=10, width=40):
    """Render the top words as a horizontal bar chart string."""
    if not counts:
        return "(no words found)"

    items = counts.most_common(top)
    longest = max(len(word) for word, _ in items)
    highest = max(count for _, count in items)

    lines = []
    for word, count in items:
        bar = "#" * max(1, round(count * width / highest))
        lines.append("{:<{}} | {:<{}} {}".format(
            word, longest, bar, width, count
        ))
    return "\n".join(lines)


def reading_stats(text):
    """Return simple statistics about the text: words, unique words, chars."""
    words = clean_words(text)
    unique = len(set(words))
    return {
        "words": len(words),
        "unique": unique,
        "characters": len(text),
        "letters": sum(1 for char in text if char.isalpha()),
        "average_word_length": (
            sum(len(word) for word in words) / len(words) if words else 0.0
        ),
    }


def run_self_test():
    """Check the counting rules on known inputs."""
    counts = count_words("The cat and the hat.")
    assert counts["the"] == 2
    assert counts["cat"] == 1
    assert counts["hat"] == 1
    assert "The" not in counts, "words should be lower-cased"

    # Punctuation is stripped, so "hello," and "hello!" group together.
    counts = count_words("Hello, hello! HELLO? ...hello")
    assert counts["hello"] == 4
    assert all(word == "hello" for word in counts)

    # Apostrophes stay inside a word but not at its edges.
    counts = count_words("don't don't dogs' 'quoted'")
    assert counts["don't"] == 2
    assert counts["dogs"] == 1
    assert counts["quoted"] == 1

    # Numbers count as words too.
    assert count_words("python 3 python 3")["3"] == 2

    # Whitespace of any kind separates words.
    counts = count_words("one\ttwo\nthree\r\nfour")
    assert len(counts) == 4

    # Empty and punctuation-only text yields no words.
    assert count_words("") == collections.Counter()
    assert count_words("!!! ??? ...") == collections.Counter()

    # The chart lists words from most to least common and honours --top.
    counts = count_words("a a a b b c")
    chart = bar_chart(counts, top=2)
    lines = chart.splitlines()
    assert len(lines) == 2
    assert lines[0].strip().startswith("a")
    assert lines[1].strip().startswith("b")
    assert "c" not in chart
    assert bar_chart(collections.Counter()) == "(no words found)"

    # Reading statistics add up.
    stats = reading_stats("one two three")
    assert stats["words"] == 3
    assert stats["unique"] == 3
    assert stats["characters"] == len("one two three")
    assert round(stats["average_word_length"], 2) == 3.67

    print("All self-tests passed (cleaning, counting, chart, statistics).")


def read_input(args):
    """Return the text to analyse from --text, --file, or standard input."""
    if args.text is not None:
        return args.text
    if args.file is not None:
        with open(args.file, "r", encoding="utf-8") as handle:
            return handle.read()
    if args.stdin:
        return sys.stdin.read()
    return None


def main():
    parser = argparse.ArgumentParser(
        description="Count word frequencies in a piece of text."
    )
    parser.add_argument("--text", help="analyze this text")
    parser.add_argument("--file", help="analyze the contents of this file")
    parser.add_argument(
        "--stdin", action="store_true", help="analyze text piped to stdin"
    )
    parser.add_argument(
        "--top", type=int, default=10, help="how many words to show (default: 10)"
    )
    parser.add_argument(
        "--test", action="store_true", help="run self-tests and exit"
    )
    args = parser.parse_args()

    if args.test:
        run_self_test()
        return 0

    text = read_input(args)
    if text is None:
        text = input("Enter some text: ")

    counts = count_words(text)
    stats = reading_stats(text)

    print("Words: {}  Unique: {}  Letters: {}  Avg length: {:.2f}".format(
        stats["words"], stats["unique"], stats["letters"],
        stats["average_word_length"],
    ))
    print()
    print("Most common words:")
    print(bar_chart(counts, top=args.top))
    return 0


if __name__ == "__main__":
    sys.exit(main())
