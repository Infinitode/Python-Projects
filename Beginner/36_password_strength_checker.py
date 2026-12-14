"""Score how strong a password is and explain how to improve it.

The checker combines two classic ideas:

* a rough entropy estimate -- length multiplied by log2 of the size of the
  character pool the password draws from;
* a set of penalties for patterns that make a password easier to guess,
  such as a dictionary word, a long run of one character, or a keyboard
  sequence like "qwerty".

Run with:
    python Beginner/36_password_strength_checker.py
    python Beginner/36_password_strength_checker.py --password "Tr0ub4dor&3"
    python Beginner/36_password_strength_checker.py --test

Only the Python standard library is used.
"""

import argparse
import math
import re
import sys

# A very small sample of the most common passwords. A real tool would load
# a much larger list, but this is enough to show the idea.
COMMON_PASSWORDS = {
    "123456", "123456789", "qwerty", "password", "12345", "1234",
    "111111", "12345678", "dragon", "123123", "baseball", "abc123",
    "football", "monkey", "letmein", "shadow", "master", "666666",
    "qwertyuiop", "123321", "mustang", "welcome", "admin", "login",
    "iloveyou", "sunshine", "princess", "trustno1", "passw0rd",
}

KEYBOARD_RUNS = (
    "qwerty", "asdfgh", "zxcvbn", "1234567890", "qazwsx", "1q2w3e",
)

SEQUENCES = "abcdefghijklmnopqrstuvwxyz0123456789"

LABELS = (
    (0, "Very Weak"),
    (20, "Weak"),
    (40, "Fair"),
    (60, "Strong"),
    (85, "Very Strong"),
)


def character_pool_size(password):
    """Return the number of possible characters the password draws from.

    A password mixing lower case, upper case, digits, and symbols is much
    harder to brute-force than one that only uses lower case letters, even
    when both have the same length.
    """
    pool = 0
    if any(char.islower() for char in password):
        pool += 26
    if any(char.isupper() for char in password):
        pool += 26
    if any(char.isdigit() for char in password):
        pool += 10
    if any(not char.isalnum() and char.isprintable() for char in password):
        pool += 33
    return pool


def estimate_entropy(password):
    """Estimate password entropy in bits."""
    if not password:
        return 0.0
    return len(password) * math.log2(max(character_pool_size(password), 1))


def find_penalties(password, entropy):
    """Return (points to subtract, list of feedback messages)."""
    lower = password.lower()
    penalty = 0
    feedback = []

    if lower in COMMON_PASSWORDS or lower.strip("0123456789!") in COMMON_PASSWORDS:
        penalty += entropy  # wipe out the score for a known password
        feedback.append("This is a very common password -- pick something unique.")

    if len(set(password)) == 1 and password:
        penalty += entropy
        feedback.append("Using the same character again and again adds no safety.")

    if re.search(r"(.)\1{2,}", password):
        penalty += min(15, entropy * 0.25)
        feedback.append("Avoid long runs of the same character (aaa, 111).")

    if any(run in lower for run in KEYBOARD_RUNS):
        penalty += min(20, entropy * 0.3)
        feedback.append("Keyboard patterns such as 'qwerty' are guessed early.")

    for index in range(len(lower) - 2):
        chunk = lower[index:index + 3]
        if chunk in SEQUENCES or chunk in SEQUENCES[::-1]:
            penalty += min(15, entropy * 0.25)
            feedback.append("Sequences such as 'abc' or '321' are easy to guess.")
            break

    if re.fullmatch(r"\d{4}", password):
        penalty += min(25, entropy * 0.5)
        feedback.append("Four digits is as weak as a bank PIN -- add more characters.")

    if re.search(r"(19|20)\d{2}", password):
        penalty += min(10, entropy * 0.15)
        feedback.append("Years and dates are popular guesses.")

    return penalty, feedback


def extra_tips(password):
    """Suggest the character types the password is missing."""
    tips = []
    if len(password) < 12:
        tips.append("Use at least 12 characters -- length matters most.")
    if not any(char.islower() for char in password):
        tips.append("Add a lower case letter.")
    if not any(char.isupper() for char in password):
        tips.append("Add an upper case letter.")
    if not any(char.isdigit() for char in password):
        tips.append("Add a digit.")
    if not any(not char.isalnum() and char.isprintable() for char in password):
        tips.append("Add a symbol such as ! ? # or %.")
    return tips


def label_for(score):
    """Turn a 0-100 score into a readable strength label."""
    result = LABELS[0][1]
    for threshold, name in LABELS:
        if score >= threshold:
            result = name
    return result


def analyze_password(password):
    """Return a report describing the password's strength.

    The report is a dict so the function is easy to test and to reuse from
    another program without parsing printed text.
    """
    entropy = estimate_entropy(password)
    penalty, feedback = find_penalties(password, entropy)

    # 80 bits is a reasonable "strong" target for a human password, so map
    # that to roughly 100 points before subtracting penalties.
    score = int(round(max(0.0, min(100.0, entropy * 100.0 / 80.0 - penalty))))
    return {
        "password": password,
        "length": len(password),
        "pool": character_pool_size(password),
        "entropy": entropy,
        "score": score,
        "label": label_for(score),
        "feedback": feedback + extra_tips(password),
    }


def print_report(report):
    """Print a human-friendly report for one password."""
    bar_filled = report["score"] // 5
    bar = "#" * bar_filled + "-" * (20 - bar_filled)
    print("\nPassword length : {}".format(report["length"]))
    print("Character pool  : {} symbols".format(report["pool"]))
    print("Estimated entropy: {:.1f} bits".format(report["entropy"]))
    print("Strength        : {} ({}/100)".format(report["label"], report["score"]))
    print("Score           : [{}]".format(bar))
    if report["feedback"]:
        print("\nHow to make it stronger:")
        for tip in report["feedback"]:
            print("  - {}".format(tip))
    else:
        print("\nNice -- no obvious weaknesses found.")


def run_self_test():
    """Check the scoring rules on a range of example passwords."""
    # An empty password has no strength at all.
    empty = analyze_password("")
    assert empty["score"] == 0
    assert empty["entropy"] == 0.0

    # Known common passwords are always labelled weak, however long.
    for weak in ("password", "123456", "qwerty", "111111"):
        report = analyze_password(weak)
        assert report["score"] < 20, weak
        assert report["label"] in ("Very Weak", "Weak"), weak

    # A long random-looking password should do well.
    strong = analyze_password("V7!qT2#zL9@pR4$w")
    assert strong["score"] >= 60, strong
    assert strong["label"] in ("Strong", "Very Strong")
    assert not any("at least 12" in tip for tip in strong["feedback"])

    # Mixing character types increases the estimated pool and the entropy.
    lower_only = analyze_password("abcdefghijkl")
    mixed = analyze_password("aBcDeFgHiJkL")
    assert mixed["pool"] > lower_only["pool"]
    assert mixed["entropy"] > lower_only["entropy"]

    # Repeated characters are penalised compared to a varied password.
    repeated = analyze_password("aaaaaaaaaaaaaaaa")
    varied = analyze_password("a8Fk2!qPz7#Lm4")
    assert repeated["score"] < varied["score"]

    # Sequences and keyboard runs produce specific feedback.
    assert any("Sequence" in tip or "keyboard" in tip.lower()
               for tip in analyze_password("abcdef1234!X")["feedback"])
    assert any("common" in tip.lower()
               for tip in analyze_password("password")["feedback"])

    # Every score stays inside the documented 0-100 range.
    for sample in ("x", "hello", "Hello123", "Summer2024!", "qwerty", ""):
        score = analyze_password(sample)["score"]
        assert 0 <= score <= 100, sample

    print("All self-tests passed (scoring, entropy, feedback).")


def main():
    parser = argparse.ArgumentParser(
        description="Check the strength of a password."
    )
    parser.add_argument(
        "--password", help="check this password instead of asking for it"
    )
    parser.add_argument(
        "--test", action="store_true", help="run self-tests and exit"
    )
    args = parser.parse_args()

    if args.test:
        run_self_test()
        return 0

    password = args.password
    if password is None:
        password = input("Enter a password to check: ")

    print_report(analyze_password(password))
    return 0


if __name__ == "__main__":
    sys.exit(main())
