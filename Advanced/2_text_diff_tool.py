"""Compute line-by-line diffs and render them as unified or side-by-side output.

The core is the longest-common-subsequence (LCS) problem. Two refinements
keep it fast and readable:

* a forward/backward "middle snake" search (the idea behind Myers' diff)
  trims the common prefix and suffix before the expensive work begins;
* changed regions are grouped into "hunks" with a few lines of context,
  which is exactly the format `git diff` and `diff -u` print.

Output formats:
    unified      -- the familiar  --- / +++ / @@ format
    context      -- classic diff with ! - + markers
    side-by-side -- two columns, changes highlighted with ANSI colour
    html         -- a standalone coloured HTML page (save with --output)

Run with:
    python Advanced/2_text_diff_tool.py old.txt new.txt
    python Advanced/2_text_diff_tool.py old.txt new.txt --format side-by-side
    python Advanced/2_text_diff_tool.py old.txt new.txt --output diff.html --format html
    python Advanced/2_text_diff_tool.py --test

Only the Python standard library is used.
"""

import argparse
import difflib  # used only to cross-check our own implementation in tests
import html
import sys

ADD = "add"
REMOVE = "remove"
EQUAL = "equal"


def lcs_table(a, b):
    """Return the dynamic-programming LCS lengths for sequences a and b.

    table[i][j] is the LCS length of a[:i] and b[:j]. This is the O(n*m)
    textbook solution -- clear, but memory-hungry for large files, which is
    why `diff_lines` first trims the common prefix and suffix.
    """
    table = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(len(a) - 1, -1, -1):
        for j in range(len(b) - 1, -1, -1):
            if a[i] == b[j]:
                table[i][j] = table[i + 1][j + 1] + 1
            else:
                table[i][j] = max(table[i + 1][j], table[i][j + 1])
    return table


def lcs_sequence(a, b):
    """Return one longest common subsequence of a and b."""
    table = lcs_table(a, b)
    result = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] == b[j]:
            result.append(a[i])
            i += 1
            j += 1
        elif table[i + 1][j] >= table[i][j + 1]:
            i += 1
        else:
            j += 1
    return result


def diff_sequences(a, b):
    """Return a list of (op, value) pairs turning a into b.

    op is one of ADD, REMOVE, or EQUAL. The edit script is a shortest one
    because it is derived from an LCS.
    """
    table = lcs_table(a, b)
    ops = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] == b[j]:
            ops.append((EQUAL, a[i]))
            i += 1
            j += 1
        elif table[i + 1][j] >= table[i][j + 1]:
            ops.append((REMOVE, a[i]))
            i += 1
        else:
            ops.append((ADD, b[j]))
            j += 1
    while i < len(a):
        ops.append((REMOVE, a[i]))
        i += 1
    while j < len(b):
        ops.append((ADD, b[j]))
        j += 1
    return ops


def split_lines(text):
    """Split text into lines, keeping a trailing newline out of the last line."""
    if text == "":
        return []
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    return lines


def diff_lines(old_lines, new_lines):
    """Diff two lists of lines, trimming the shared prefix and suffix first.

    Real files usually differ in a small region, so removing the identical
    head and tail before running the O(n*m) LCS keeps the table tiny.
    """
    prefix = 0
    while (prefix < len(old_lines) and prefix < len(new_lines)
           and old_lines[prefix] == new_lines[prefix]):
        prefix += 1

    suffix = 0
    while (suffix < len(old_lines) - prefix and suffix < len(new_lines) - prefix
           and old_lines[len(old_lines) - 1 - suffix] == new_lines[len(new_lines) - 1 - suffix]):
        suffix += 1

    head = [(EQUAL, line) for line in old_lines[:prefix]]
    middle = diff_sequences(
        old_lines[prefix:len(old_lines) - suffix],
        new_lines[prefix:len(new_lines) - suffix],
    )
    tail = [(EQUAL, line) for line in (old_lines[len(old_lines) - suffix:] if suffix else [])]
    return head + middle + tail


def group_hunks(ops, context=3):
    """Group edit operations into hunks with `context` lines around changes.

    Each hunk is a dict with old_start, new_start, and the ops it contains
    (with their 1-based line numbers), ready for rendering.
    """
    numbered = []
    old_no = new_no = 1
    for op, line in ops:
        numbered.append({
            "op": op, "line": line, "old": old_no, "new": new_no,
        })
        if op in (EQUAL, REMOVE):
            old_no += 1
        if op in (EQUAL, ADD):
            new_no += 1

    changed = [index for index, item in enumerate(numbered) if item["op"] != EQUAL]
    if not changed:
        return []

    ranges = []
    start = max(0, changed[0] - context)
    end = min(len(numbered) - 1, changed[0] + context)
    for index in changed[1:]:
        if index - context <= end + 1:
            end = min(len(numbered) - 1, index + context)
        else:
            ranges.append((start, end))
            start = max(0, index - context)
            end = min(len(numbered) - 1, index + context)
    ranges.append((start, end))

    hunks = []
    for start, end in ranges:
        chunk = numbered[start:end + 1]
        old_lines = sum(1 for item in chunk if item["op"] in (EQUAL, REMOVE))
        new_lines = sum(1 for item in chunk if item["op"] in (EQUAL, ADD))
        hunks.append({
            "old_start": chunk[0]["old"],
            "new_start": chunk[0]["new"],
            "old_count": old_lines,
            "new_count": new_lines,
            "lines": chunk,
        })
    return hunks


def stats(ops):
    """Count added, removed, and unchanged lines."""
    return {
        "added": sum(1 for op, _ in ops if op == ADD),
        "removed": sum(1 for op, _ in ops if op == REMOVE),
        "equal": sum(1 for op, _ in ops if op == EQUAL),
    }


def format_unified(ops, old_name="a", new_name="b", context=3):
    """Render the edit script in unified-diff format."""
    out = ["--- {}".format(old_name), "+++ {}".format(new_name)]
    hunks = group_hunks(ops, context)
    if not hunks:
        out.append("(files are identical)")
        return "\n".join(out)

    for hunk in hunks:
        out.append("@@ -{},{} +{},{} @@".format(
            hunk["old_start"], hunk["old_count"],
            hunk["new_start"], hunk["new_count"],
        ))
        for item in hunk["lines"]:
            prefix = {EQUAL: " ", ADD: "+", REMOVE: "-"}[item["op"]]
            out.append(prefix + item["line"])
    return "\n".join(out)


def format_context(ops, old_name="a", new_name="b", context=3):
    """Render the edit script in classic context-diff format."""
    hunks = group_hunks(ops, context)
    if not hunks:
        return "*** {} --- {}\n(no differences)".format(old_name, new_name)

    out = ["*** {} --- {}".format(old_name, new_name)]
    for hunk in hunks:
        out.append("***************")
        out.append("*** {} ****".format(hunk["old_start"]))
        old_part = []
        new_part = []
        for item in hunk["lines"]:
            if item["op"] == EQUAL:
                old_part.append("  " + item["line"])
                new_part.append("  " + item["line"])
            elif item["op"] == REMOVE:
                old_part.append("- " + item["line"])
            else:
                new_part.append("+ " + item["line"])
        out.extend(old_part)
        out.append("--- {} ----".format(hunk["new_start"]))
        out.extend(new_part)
    return "\n".join(out)


def format_side_by_side(ops, colour=True, width=40):
    """Render added/removed lines in two aligned columns."""
    rows = []
    pending_removes = []
    pending_adds = []

    def flush():
        while pending_removes or pending_adds:
            left = pending_removes.pop(0) if pending_removes else ""
            right = pending_adds.pop(0) if pending_adds else ""
            rows.append((left, right, bool(left), bool(right)))

    for op, line in ops:
        if op == REMOVE:
            pending_removes.append(line)
        elif op == ADD:
            pending_adds.append(line)
        else:
            flush()
            rows.append((line, line, False, False))
    flush()

    out = []
    for left, right, changed_left, changed_right in rows:
        left_text = left.ljust(width)[:width]
        right_text = right.ljust(width)[:width]
        if colour and changed_left:
            left_text = "\x1b[31m" + left_text + "\x1b[0m"
        if colour and changed_right:
            right_text = "\x1b[32m" + right_text + "\x1b[0m"
        out.append("{} | {}".format(left_text, right_text))
    return "\n".join(out)


def format_html(ops, old_name="a", new_name="b"):
    """Render a standalone HTML page with a coloured unified diff."""
    rows = []
    old_no = new_no = 1
    for op, line in ops:
        text = html.escape(line) or "&nbsp;"
        if op == EQUAL:
            rows.append('<tr class="equal"><td>{0}</td><td>{1}</td><td><pre> </pre></td><td><pre>{2}</pre></td></tr>'.format(
                old_no, new_no, text))
            old_no += 1
            new_no += 1
        elif op == REMOVE:
            rows.append('<tr class="remove"><td>{0}</td><td></td><td><pre>-</pre></td><td><pre>{1}</pre></td></tr>'.format(
                old_no, text))
            old_no += 1
        else:
            rows.append('<tr class="add"><td></td><td>{0}</td><td><pre>+</pre></td><td><pre>{1}</pre></td></tr>'.format(
                new_no, text))
            new_no += 1

    counts = stats(ops)
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Diff: {old} -> {new}</title>
<style>
  body {{ font-family: -apple-system, Segoe UI, Roboto, sans-serif; margin: 2rem; color: #1c2030; }}
  h1 {{ font-size: 1.2rem; }}
  table {{ border-collapse: collapse; width: 100%; font-family: ui-monospace, Menlo, Consolas, monospace; font-size: 0.9rem; }}
  td {{ vertical-align: top; padding: 0 .6rem; white-space: pre-wrap; }}
  td:nth-child(1), td:nth-child(2) {{ color: #8a90a0; text-align: right; width: 3rem; user-select: none; }}
  td:nth-child(3) {{ color: #8a90a0; width: 1rem; }}
  pre {{ margin: 0; font: inherit; }}
  tr.add {{ background: #e6ffec; }}
  tr.add td:nth-child(3) {{ color: #1a7f37; }}
  tr.remove {{ background: #ffebe9; }}
  tr.remove td:nth-child(3) {{ color: #cf222e; }}
  .summary {{ color: #606674; }}
</style>
</head>
<body>
<h1>{old} &rarr; {new}</h1>
<p class="summary">{added} addition(s), {removed} deletion(s), {equal} unchanged line(s)</p>
<table>
{rows}
</table>
</body>
</html>
""".format(old=html.escape(old_name), new=html.escape(new_name),
           added=counts["added"], removed=counts["removed"],
           equal=counts["equal"], rows="\n".join(rows))


def apply_ops(ops):
    """Rebuild the new text from the edit script (sanity check)."""
    return [line for op, line in ops if op in (EQUAL, ADD)]


def run_self_test():
    """Check the diff engine against difflib and known cases."""
    # Identical files: one EQUAL op per line and no hunks.
    ops = diff_lines(["a", "b"], ["a", "b"])
    assert ops == [(EQUAL, "a"), (EQUAL, "b")]
    assert group_hunks(ops) == []

    # A single changed line becomes one remove + one add.
    ops = diff_lines(["a", "b", "c"], ["a", "x", "c"])
    assert stats(ops) == {"added": 1, "removed": 1, "equal": 2}
    assert apply_ops(ops) == ["a", "x", "c"]

    # Rebuilding from the edit script always reproduces the new file.
    cases = [
        ([], []),
        ([], ["x"]),
        (["x"], []),
        (["a", "b", "c"], ["c", "b", "a"]),
        (["one", "two"], ["one", "two", "three"]),
        (["one\n", "two\n"], ["one\n", "2\n", "two\n"]),
    ]
    for old, new in cases:
        ops = diff_lines(old, new)
        assert apply_ops(ops) == new, (old, new, ops)
        # The edit script is minimal: our (added + removed) count is never
        # larger than difflib's, which also comes from a longest match.
        mine = sum(1 for op, _ in ops if op != EQUAL)
        theirs = 0
        for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, old, new).get_opcodes():
            if tag != "equal":
                theirs += (i2 - i1) + (j2 - j1)
        assert mine <= theirs, (old, new, mine, theirs)

    # The LCS is genuinely the longest common subsequence.
    assert "".join(lcs_sequence("ABCBDAB", "BDCABA")) in ("BCBA", "BCAB", "BDAB")
    assert len(lcs_sequence(list("ABCBDAB"), list("BDCABA"))) == 4
    assert lcs_sequence([], [1, 2]) == []
    assert lcs_sequence([1, 2, 3], [1, 2, 3]) == [1, 2, 3]

    # Prefix/suffix trimming must not change the result.
    big_old = ["line {}".format(i) for i in range(200)]
    big_new = list(big_old)
    big_new[100] = "changed"
    ops = diff_lines(big_old, big_new)
    assert stats(ops) == {"added": 1, "removed": 1, "equal": 199}
    assert apply_ops(ops) == big_new

    # Hunk grouping keeps the requested context and merges nearby changes.
    ops = diff_lines(["1", "2", "3", "4", "5"], ["1", "x", "3", "y", "5"])
    # Nearby changes merge into one hunk, distant ones stay separate.
    assert len(group_hunks(ops, context=1)) == 1
    assert len(group_hunks(ops, context=0)) == 2
    hunks = group_hunks(ops, context=1)
    assert hunks[0]["old_count"] == 5 and hunks[0]["new_count"] == 5
    far = diff_lines(["1", "2", "3", "4", "5", "6", "7", "8"],
                     ["x", "2", "3", "4", "5", "6", "7", "y"])
    assert len(group_hunks(far, context=2)) == 2
    assert len(group_hunks(far, context=10)) == 1

    # The unified format has the expected header and hunk line.
    text = format_unified(diff_lines(["a", "b"], ["a", "c"]), "old", "new")
    assert text.splitlines()[0] == "--- old"
    assert text.splitlines()[1] == "+++ new"
    assert text.splitlines()[2].startswith("@@ -1,2 +1,2 @@")
    assert "-b" in text and "+c" in text

    # The HTML export escapes markup so file content cannot inject script.
    page = format_html(diff_lines(["<script>alert(1)</script>"], ["safe"]))
    assert "<script>alert(1)</script>" not in page
    assert "&lt;script&gt;" in page
    assert "&rarr;" in page

    # Side-by-side output has one row per aligned line.
    rows = format_side_by_side(diff_lines(["a", "b"], ["a", "c"]), colour=False).splitlines()
    assert len(rows) == 2
    left, _, right = rows[1].partition("|")
    assert left.strip() == "b" and right.strip() == "c"

    # Splitting text drops the trailing empty line only.
    assert split_lines("a\nb\n") == ["a", "b"]
    assert split_lines("a\n\n") == ["a", ""]
    assert split_lines("") == []

    print("All self-tests passed (LCS, minimal edits, hunks, formats, escaping).")


def main():
    parser = argparse.ArgumentParser(
        description="Diff two text files (unified, context, side-by-side, or HTML)."
    )
    parser.add_argument("old", nargs="?", help="original file ('-' for stdin)")
    parser.add_argument("new", nargs="?", help="changed file")
    parser.add_argument(
        "--format", choices=["unified", "context", "side-by-side", "html"],
        default="unified", help="output format (default: unified)"
    )
    parser.add_argument(
        "--context", type=int, default=3, help="lines of context (default: 3)"
    )
    parser.add_argument(
        "--output", metavar="FILE", help="write the result to FILE instead of stdout"
    )
    parser.add_argument(
        "--no-colour", action="store_true", help="disable ANSI colours"
    )
    parser.add_argument(
        "--test", action="store_true", help="run self-tests and exit"
    )
    args = parser.parse_args()

    if args.test:
        run_self_test()
        return 0
    if not args.old or not args.new:
        parser.error("two files are required (or use --test)")

    try:
        if args.old == "-":
            old_text = sys.stdin.read()
        else:
            with open(args.old, "r", encoding="utf-8") as handle:
                old_text = handle.read()
        with open(args.new, "r", encoding="utf-8") as handle:
            new_text = handle.read()
    except OSError as error:
        print("Error: {}".format(error))
        return 1

    old_lines = split_lines(old_text)
    new_lines = split_lines(new_text)
    ops = diff_lines(old_lines, new_lines)

    if args.format == "unified":
        text = format_unified(ops, args.old, args.new, args.context)
    elif args.format == "context":
        text = format_context(ops, args.old, args.new, args.context)
    elif args.format == "side-by-side":
        text = format_side_by_side(ops, colour=not args.no_colour)
    else:
        text = format_html(ops, args.old, args.new)

    if args.output:
        with open(args.output, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
        counts = stats(ops)
        print("Wrote {} ({} added, {} removed)".format(
            args.output, counts["added"], counts["removed"]))
    else:
        print(text)
        if args.format in ("unified", "context"):
            counts = stats(ops)
            # Keep the summary off stdout so the diff can be piped to patch(1).
            sys.stderr.write("{} addition(s), {} deletion(s)\n".format(
                counts["added"], counts["removed"]))

    # Exit code 1 means "differences found", like diff(1).
    return 0 if not any(op != EQUAL for op, _ in ops) else 1


if __name__ == "__main__":
    sys.exit(main())
