"""Query JSON documents with a small JSONPath-style query language.

The engine parses a path expression into a list of steps, then walks the
document, collecting every value the path selects. Because a path can match
more than one place (wildcards and recursive descent), every query returns
a list of matches, each with the value and where it was found.

Supported syntax:

    $                      the root of the document
    .name  or ["name"]     a member of an object
    [0]  or [-1]           an array index (negative counts from the end)
    [*]  or .*             every item of an array or object
    ..name  or ..[0]       recursive descent -- search every level
    [1:3] [::2] [:2] [2:]  array slices, like Python's
    [?(@.age > 30)]        filter (== != < <= > >=), or [?(@.email)] for
                           "has this field"

Run with:
    python Advanced/3_json_query_engine.py --file data.json --path '$.users[*].name'
    python Advanced/3_json_query_engine.py --json '{"a": {"b": [1, 2, 3]}}' --path '$.a.b[-1]'
    python Advanced/3_json_query_engine.py --file data.json --path '$..id'
    python Advanced/3_json_query_engine.py --file data.json --path '$.users[?(@.age >= 30)].name'
    python Advanced/3_json_query_engine.py --test

Only the Python standard library is used.
"""

import argparse
import json
import re
import sys


class QueryError(ValueError):
    """Raised when a path expression cannot be parsed."""


# ---------------------------------------------------------------------------
# Parsing
# ---------------------------------------------------------------------------

NAME_RE = re.compile(r"[A-Za-z_][A-Za-z0-9_-]*")
INDEX_RE = re.compile(r"-?\d+")
SLICE_RE = re.compile(r"^(-?\d*):(-?\d*)(?::(-?\d*))?$")
FILTER_RE = re.compile(
    r"^\?\(\s*@((?:\.[A-Za-z_][A-Za-z0-9_-]*|\[-?\d+\]|\[\*\])*)"
    r"\s*(?:(==|!=|<=|>=|<|>)\s*(.+?))?\s*\)$"
)


def parse_literal(text):
    """Parse a literal on the right-hand side of a filter comparison."""
    text = text.strip()
    if len(text) >= 2 and text[0] == text[-1] and text[0] in "\"'":
        return text[1:-1]
    lowered = text.lower()
    if lowered == "true":
        return True
    if lowered == "false":
        return False
    if lowered in ("null", "none"):
        return None
    try:
        return int(text)
    except ValueError:
        pass
    try:
        return float(text)
    except ValueError:
        raise QueryError("'{}' is not a valid literal".format(text))


def parse_bracket(inner):
    """Turn the text inside [...] into a step tuple."""
    inner = inner.strip()
    if inner == "*":
        return ("wildcard",)
    if inner.startswith("?"):
        return parse_filter(inner)
    if INDEX_RE.fullmatch(inner):
        return ("index", int(inner))
    if ":" in inner:
        match = SLICE_RE.match(inner)
        if not match:
            raise QueryError("invalid slice '[{}]'".format(inner))
        start, stop, step = match.groups()
        return (
            "slice",
            int(start) if start else None,
            int(stop) if stop else None,
            int(step) if step else None,
        )
    if len(inner) >= 2 and inner[0] == inner[-1] and inner[0] in "\"'":
        return ("key", inner[1:-1])
    raise QueryError("cannot understand '[{}]'".format(inner))


def parse_filter(inner):
    """Turn '?(@.age > 30)' into a filter step."""
    match = FILTER_RE.match(inner)
    if not match:
        raise QueryError(
            "invalid filter '{}' -- expected ?(@.field op value)".format(inner)
        )
    sub_path, operator, literal = match.groups()
    steps = parse_path("$" + sub_path) if sub_path else []
    predicate = {
        "steps": steps,
        "operator": operator,
        "value": parse_literal(literal) if operator else None,
    }
    return ("filter", predicate)


def parse_path(path):
    """Parse a path expression into a list of steps.

    The expression must start with '$' (the root); '[0]' is also accepted
    as shorthand for '$.<root>[0]'.
    """
    if not isinstance(path, str) or not path.strip():
        raise QueryError("empty path")
    path = path.strip()
    if path == "$":
        return []
    if not path.startswith("$"):
        path = "$." + path.lstrip(".")

    steps = []
    position = 1
    while position < len(path):
        char = path[position]
        if char == ".":
            if path.startswith("..", position):
                position += 2
                if position < len(path) and path[position] == "[":
                    end = find_bracket_end(path, position)
                    step = parse_bracket(path[position + 1:end])
                    steps.append(("descend", step))
                    position = end + 1
                    continue
                if position < len(path) and path[position] == "*":
                    steps.append(("descend", ("wildcard",)))
                    position += 1
                    continue
                match = NAME_RE.match(path, position)
                if not match:
                    raise QueryError("expected a name after '..' at position {}".format(position))
                steps.append(("descend", ("key", match.group(0))))
                position = match.end()
                continue

            position += 1
            if position < len(path) and path[position] == "*":
                steps.append(("wildcard",))
                position += 1
                continue
            match = NAME_RE.match(path, position)
            if not match:
                raise QueryError("expected a name after '.' at position {}".format(position))
            steps.append(("key", match.group(0)))
            position = match.end()
        elif char == "[":
            end = find_bracket_end(path, position)
            steps.append(parse_bracket(path[position + 1:end]))
            position = end + 1
        else:
            raise QueryError("unexpected character {!r} at position {}".format(char, position))
    return steps


def find_bracket_end(path, start):
    """Return the index of the ']' matching the '[' at start (handles nesting)."""
    depth = 0
    quote = None
    for index in range(start, len(path)):
        char = path[index]
        if quote:
            if char == quote:
                quote = None
            continue
        if char in "\"'":
            quote = char
        elif char == "[":
            depth += 1
        elif char == "]":
            depth -= 1
            if depth == 0:
                return index
    raise QueryError("unclosed '[' in path")


# ---------------------------------------------------------------------------
# Evaluation
# ---------------------------------------------------------------------------

def child_values(value):
    """Every child value of an object or array (nothing for scalars)."""
    if isinstance(value, dict):
        return list(value.values())
    if isinstance(value, list):
        return list(value)
    return []


def descend(value):
    """Yield value and every nested value beneath it (depth first)."""
    yield value
    for child in child_values(value):
        for nested in descend(child):
            yield nested


def compare(left, operator, right):
    """Apply a filter comparison, returning False instead of raising."""
    if operator is None:
        return True
    if operator == "==":
        return left == right
    if operator == "!=":
        return left != right
    if isinstance(left, bool) or isinstance(right, bool):
        return False
    try:
        if operator == "<":
            return left < right
        if operator == "<=":
            return left <= right
        if operator == ">":
            return left > right
        if operator == ">=":
            return left >= right
    except TypeError:
        return False
    return False


def matches_filter(value, predicate):
    """True if the candidate value satisfies the filter predicate."""
    results = apply_steps([([], value)], predicate["steps"])
    if not results:
        return False
    candidate = results[0][1]
    return compare(candidate, predicate["operator"], predicate["value"])


def segments_path(segments):
    """Format tracked path segments as a readable JSONPath-like string."""
    text = "$"
    for segment in segments:
        if isinstance(segment, int):
            text += "[{}]".format(segment)
        else:
            text += "['{}']".format(segment)
    return text


def apply_step(candidates, step):
    """Apply one step to every candidate, returning new (path, value) pairs."""
    kind = step[0]
    output = []

    for segments, value in candidates:
        if kind == "key":
            if isinstance(value, dict) and step[1] in value:
                output.append((segments + [step[1]], value[step[1]]))
        elif kind == "index":
            if isinstance(value, list):
                index = step[1]
                if index < 0:
                    index += len(value)
                if 0 <= index < len(value):
                    output.append((segments + [index], value[index]))
        elif kind == "wildcard":
            if isinstance(value, dict):
                for name, child in value.items():
                    output.append((segments + [name], child))
            elif isinstance(value, list):
                for index, child in enumerate(value):
                    output.append((segments + [index], child))
        elif kind == "slice":
            if isinstance(value, list):
                start, stop, stride = step[1], step[2], step[3]
                for index in range(len(value))[slice(start, stop, stride)]:
                    output.append((segments + [index], value[index]))
        elif kind == "descend":
            inner = step[1]
            if inner[0] == "key":
                for node in descend(value):
                    if isinstance(node, dict) and inner[1] in node:
                        output.append((segments + [inner[1]], node[inner[1]]))
            elif inner[0] == "wildcard":
                for node in descend(value):
                    for child in child_values(node):
                        output.append((segments + ["*"], child))
            else:
                for node in descend(value):
                    for path, child in apply_step([(segments, node)], inner):
                        output.append((path, child))
        elif kind == "filter":
            items = value.items() if isinstance(value, dict) else enumerate(value) if isinstance(value, list) else []
            for name, child in items:
                if matches_filter(child, step[1]):
                    output.append((segments + [name], child))
        else:  # pragma: no cover - guarded by the parser
            raise QueryError("unknown step {!r}".format(kind))

    return output


def apply_steps(candidates, steps):
    """Run a list of steps over a list of (path, value) candidates."""
    for step in steps:
        candidates = apply_step(candidates, step)
        if not candidates:
            break
    return candidates


def query(document, path):
    """Run a path expression against a parsed JSON document.

    Returns a list of dicts with 'path' (where the value was found) and
    'value'. An empty list means the path matched nothing, which is not an
    error -- JSON documents are sparse by nature.
    """
    steps = parse_path(path)
    results = apply_steps([([], document)], steps)
    return [{"path": segments_path(segments), "value": value}
            for segments, value in results]


def to_json(value):
    """Compact JSON rendering used for match output."""
    return json.dumps(value, ensure_ascii=False, sort_keys=False)


# ---------------------------------------------------------------------------
# Self-test
# ---------------------------------------------------------------------------

SAMPLE = {
    "store": {
        "name": "Corner Shop",
        "books": [
            {"title": "Dune", "price": 12, "tags": ["scifi", "classic"]},
            {"title": "Emma", "price": 7, "tags": ["classic"]},
            {"title": "Neuromancer", "price": 10, "tags": ["scifi"]},
        ],
        "staff": {"manager": {"name": "Ana", "age": 41}, "clerk": {"age": 22}},
    },
    "open": True,
}


def values(document, path):
    """Helper for tests: just the matched values."""
    return [match["value"] for match in query(document, path)]


def run_self_test():
    """Exercise the parser and evaluator on a sample document."""
    # Keys, nesting, and the root.
    assert values(SAMPLE, "$") == [SAMPLE]
    assert values(SAMPLE, "$.store.name") == ["Corner Shop"]
    assert values(SAMPLE, "$.open") == [True]
    assert values(SAMPLE, '$.store["name"]') == ["Corner Shop"]
    assert values(SAMPLE, "$.missing") == []

    # Array indices, including negative ones, and out-of-range.
    assert values(SAMPLE, "$.store.books[0].title") == ["Dune"]
    assert values(SAMPLE, "$.store.books[-1].title") == ["Neuromancer"]
    assert values(SAMPLE, "$.store.books[9].title") == []

    # Wildcards over arrays and objects.
    assert values(SAMPLE, "$.store.books[*].price") == [12, 7, 10]
    assert sorted(values(SAMPLE, "$.store.staff[*].age")) == [22, 41]
    assert values(SAMPLE, "$.store.books[0].tags[*]") == ["scifi", "classic"]

    # Slices follow Python's rules, including the step.
    assert values(SAMPLE, "$.store.books[:2].price") == [12, 7]
    assert values(SAMPLE, "$.store.books[::-1].price") == [10, 7, 12]
    assert values(SAMPLE, "$.store.books[1::2].price") == [7]

    # Recursive descent finds every match, not just the first.
    assert sorted(values(SAMPLE, "$..title")) == ["Dune", "Emma", "Neuromancer"]
    assert sorted(values(SAMPLE, "$..age")) == [22, 41]
    assert len(values(SAMPLE, "$..[*]")) > 5

    # Filters on numbers, strings, and field existence.
    assert values(SAMPLE, "$.store.books[?(@.price > 9)].title") == ["Dune", "Neuromancer"]
    assert values(SAMPLE, "$.store.books[?(@.price <= 10)].title") == ["Emma", "Neuromancer"]
    assert values(SAMPLE, "$.store.books[?(@.title == 'Emma')].price") == [7]
    assert values(SAMPLE, "$.store.books[?(@.price != 12)]") == SAMPLE["store"]["books"][1:]
    assert values(SAMPLE, "$.store.staff[*][?(@.age)]") == []  # filters need a list
    assert values(SAMPLE, "$.store.books[?(@.tags)]") == SAMPLE["store"]["books"]
    assert values(SAMPLE, "$..books[?(@.price >= 10)][?(@.tags)].title") == []

    # Reported locations point at the matched value.
    matches = query(SAMPLE, "$.store.books[1].title")
    assert matches[0]["path"] == "$['store']['books'][1]['title']"
    assert matches[0]["value"] == "Emma"

    # Comparisons between incompatible types return no match instead of
    # raising TypeError.
    assert values(SAMPLE, "$.store.books[?(@.title > 3)]") == []
    assert values(SAMPLE, "$.store.books[?(@.tags > 3)]") == []

    # Scalars have no children, so deeper paths simply match nothing.
    assert values(SAMPLE, "$.open.child") == []
    assert values(SAMPLE, "$.store.name[0]") == []

    # Literal parsing.
    assert parse_literal("'hi'") == "hi"
    assert parse_literal("42") == 42
    assert parse_literal("-1.5") == -1.5
    assert parse_literal("true") is True
    assert parse_literal("null") is None
    for bad in ("abc", "1.2.3"):
        try:
            parse_literal(bad)
        except QueryError:
            pass
        else:
            raise AssertionError("expected QueryError for {!r}".format(bad))

    # Malformed paths are rejected with a QueryError.
    bad_paths = ("", "$.", "$[", "$.a[", "$..", "$[?(@.a >)]", "$.a[b]", "$.a[1:2:3:4]")
    for path in bad_paths:
        try:
            parse_path(path)
        except QueryError:
            pass
        else:
            raise AssertionError("expected QueryError for {!r}".format(path))

    # A path may omit the leading '$'.
    assert values(SAMPLE, "store.name") == ["Corner Shop"]

    # Querying real JSON text is the end-to-end path.
    document = json.loads(json.dumps(SAMPLE))
    assert values(document, "$..price") == [12, 7, 10]

    print("All self-tests passed (keys, indices, wildcards, descent, slices, filters).")


def main():
    parser = argparse.ArgumentParser(
        description="Query JSON with a small JSONPath-style language."
    )
    parser.add_argument("--file", help="JSON file to query")
    parser.add_argument("--json", help="JSON text to query instead of a file")
    parser.add_argument(
        "--path", default="$", help="query path, e.g. '$.users[*].name' (default: $)"
    )
    parser.add_argument(
        "--count", action="store_true", help="print only the number of matches"
    )
    parser.add_argument(
        "--values-only", action="store_true", help="print values without their paths"
    )
    parser.add_argument(
        "--test", action="store_true", help="run self-tests and exit"
    )
    args = parser.parse_args()

    if args.test:
        run_self_test()
        return 0

    if not args.file and args.json is None:
        parser.error("provide --file or --json")
    try:
        if args.json is not None:
            document = json.loads(args.json)
        else:
            with open(args.file, "r", encoding="utf-8") as handle:
                document = json.load(handle)
    except (OSError, ValueError) as error:
        print("Error reading JSON: {}".format(error))
        return 2

    try:
        matches = query(document, args.path)
    except QueryError as error:
        print("Error in path: {}".format(error))
        return 2

    if args.count:
        print(len(matches))
        return 0
    if not matches:
        print("No matches.", file=sys.stderr)
        return 1

    for match in matches:
        if args.values_only:
            print(to_json(match["value"]))
        else:
            print("{} = {}".format(match["path"], to_json(match["value"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
