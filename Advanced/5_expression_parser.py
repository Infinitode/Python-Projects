"""A calculator that actually understands maths: lexer, parser, and evaluator.

Most toy calculators `eval()` a string or handle only + - * /. This one
implements the whole pipeline by hand:

    tokenize  -> turn "2*(3+4)" into NUMBER, STAR, LPAREN, ... tokens
    parse     -> build an abstract syntax tree with recursive descent
    evaluate  -> walk the tree, then print the result

It supports the usual precedence rules, unary minus, functions (sqrt, sin,
abs, min, max, ...), constants (pi, e), variables (--var x=3), and a right-
associative power operator. Errors point at the exact position that failed.

Run with:
    python Advanced/5_expression_parser.py --expression "2 + 3 * 4"
    python Advanced/5_expression_parser.py --expression "sqrt(16) + max(2, 7, 1)"
    python Advanced/5_expression_parser.py --expression "x^2 + 1" --var x=3
    python Advanced/5_expression_parser.py --expression "2^3^2"      # right-assoc
    python Advanced/5_expression_parser.py --tree "1 + 2 * 3"        # print the AST
    python Advanced/5_expression_parser.py --test

Only the Python standard library is used.
"""

import argparse
import math
import sys

# ---------------------------------------------------------------------------
# Tokens
# ---------------------------------------------------------------------------

NUMBER = "NUMBER"
NAME = "NAME"
OPERATOR = "OPERATOR"
LPAREN = "LPAREN"
RPAREN = "RPAREN"
COMMA = "COMMA"
END = "END"

SINGLE_CHAR = {
    "+": (OPERATOR, "+"), "-": (OPERATOR, "-"), "*": (OPERATOR, "*"),
    "/": (OPERATOR, "/"), "%": (OPERATOR, "%"), "^": (OPERATOR, "^"),
    "(": (LPAREN, "("), ")": (RPAREN, ")"), ",": (COMMA, ","),
}

TWO_CHAR = {"**": (OPERATOR, "^"), "//": (OPERATOR, "//")}


KIND_LABELS = {
    RPAREN: "')'", LPAREN: "'('", COMMA: "','", NUMBER: "a number",
    NAME: "a name", OPERATOR: "an operator", END: "end of expression",
}


class Token:
    """A lexical token with its kind, value, and position in the input."""

    def __init__(self, kind, value, position):
        self.kind = kind
        self.value = value
        self.position = position

    def __repr__(self):
        return "Token({}, {!r}, {})".format(self.kind, self.value, self.position)

    def __eq__(self, other):
        return (isinstance(other, Token) and self.kind == other.kind
                and self.value == other.value and self.position == other.position)


class ParseError(ValueError):
    """Raised for both syntax and evaluation problems, with a position."""


def tokenize(text, variables=None):
    """Split expression text into tokens, raising ParseError on bad input.

    Variable names are known in advance so a name is never confused with
    the 'e' in scientific notation: "2e3" is 2000, but "2 * e" is 2 * e.
    """
    variables = variables or {}
    tokens = []
    position = 0
    length = len(text)

    while position < length:
        char = text[position]

        if char.isspace():
            position += 1
            continue

        if char.isdigit() or (char == "." and position + 1 < length
                              and text[position + 1].isdigit()):
            start = position
            seen_dot = False
            seen_exponent = False
            while position < length:
                current = text[position]
                if current.isdigit():
                    position += 1
                elif current == "." and not seen_dot and not seen_exponent:
                    seen_dot = True
                    position += 1
                elif (current in "eE" and not seen_exponent
                      and position + 1 < length
                      and (text[position + 1].isdigit()
                           or (text[position + 1] in "+-" and position + 2 < length
                               and text[position + 2].isdigit()))
                      and text[start:position] not in variables):
                    seen_exponent = True
                    position += 2
                else:
                    break
            literal = text[start:position]
            try:
                value = float(literal) if ("." in literal or "e" in literal.lower()) else int(literal)
            except ValueError:
                raise ParseError("invalid number {!r} at position {}".format(literal, start))
            tokens.append(Token(NUMBER, value, start))
            continue

        if char.isalpha() or char == "_":
            start = position
            while position < length and (text[position].isalnum() or text[position] == "_"):
                position += 1
            tokens.append(Token(NAME, text[start:position], start))
            continue

        pair = text[position:position + 2]
        if pair in TWO_CHAR:
            tokens.append(Token(TWO_CHAR[pair][0], TWO_CHAR[pair][1], position))
            position += 2
            continue

        if char in SINGLE_CHAR:
            kind, value = SINGLE_CHAR[char]
            tokens.append(Token(kind, value, position))
            position += 1
            continue

        raise ParseError("unexpected character {!r} at position {}".format(char, position))

    tokens.append(Token(END, None, length))
    return tokens


# ---------------------------------------------------------------------------
# Parser
# ---------------------------------------------------------------------------

FUNCTIONS = {
    "sqrt": (1, math.sqrt), "abs": (1, abs), "floor": (1, math.floor),
    "ceil": (1, math.ceil), "round": (1, round), "sin": (1, math.sin),
    "cos": (1, math.cos), "tan": (1, math.tan), "asin": (1, math.asin),
    "acos": (1, math.acos), "atan": (1, math.atan), "log": (1, math.log),
    "log2": (1, math.log2), "log10": (1, math.log10), "exp": (1, math.exp),
    "degrees": (1, math.degrees), "radians": (1, math.radians),
    "pow": (2, math.pow), "hypot": (2, math.hypot),
    "min": (None, min), "max": (None, max), "gcd": (None, math.gcd),
}

CONSTANTS = {"pi": math.pi, "e": math.e, "tau": math.tau, "inf": math.inf}

# Binding powers. Power binds tighter than unary minus and is right
# associative, so -2^2 is -4 and 2^3^2 is 2^(3^2).
POWER_PRECEDENCE = 40
UNARY_PRECEDENCE = 30


class Parser:
    """A recursive-descent parser producing a tuple-based AST.

    AST nodes: ("number", value), ("name", name), ("unary", op, node),
    ("binary", op, left, right), ("call", name, [args]).
    """

    def __init__(self, tokens):
        self.tokens = tokens
        self.index = 0

    # -- token helpers -----------------------------------------------------
    def peek(self):
        return self.tokens[self.index]

    def advance(self):
        token = self.tokens[self.index]
        self.index += 1
        return token

    def expect(self, kind):
        token = self.peek()
        if token.kind != kind:
            found = "end of expression" if token.kind == END else repr(token.value)
            raise ParseError("expected {} at position {}, found {}".format(
                KIND_LABELS.get(kind, kind), token.position, found))
        return self.advance()

    # -- grammar -----------------------------------------------------------
    def parse(self):
        node = self.parse_expression(0)
        if self.peek().kind != END:
            token = self.peek()
            raise ParseError("unexpected {!r} at position {}".format(
                token.value, token.position))
        return node

    def parse_expression(self, min_precedence):
        left = self.parse_prefix()
        while True:
            token = self.peek()
            if token.kind != OPERATOR:
                break
            precedence = POWER_PRECEDENCE if token.value == "^" else {
                "+": 10, "-": 10, "*": 20, "/": 20, "//": 20, "%": 20,
            }[token.value]
            if precedence < min_precedence:
                break
            self.advance()
            # '^' associates to the right; everything else to the left.
            next_min = precedence if token.value == "^" else precedence + 1
            right = self.parse_expression(next_min)
            left = ("binary", token.value, left, right)
        return left

    def parse_prefix(self):
        token = self.advance()
        if token.kind == NUMBER:
            return ("number", token.value)
        if token.kind == OPERATOR and token.value in ("+", "-"):
            operand = self.parse_expression(UNARY_PRECEDENCE)
            return ("unary", token.value, operand)
        if token.kind == LPAREN:
            node = self.parse_expression(0)
            self.expect(RPAREN)
            return node
        if token.kind == NAME:
            if self.peek().kind == LPAREN:
                return self.parse_call(token)
            return ("name", token.value)
        if token.kind == END:
            raise ParseError("expression ends unexpectedly at position {}".format(
                token.position))
        raise ParseError("unexpected {!r} at position {}".format(
            token.value, token.position))

    def parse_call(self, name_token):
        self.expect(LPAREN)
        arguments = []
        if self.peek().kind != RPAREN:
            while True:
                arguments.append(self.parse_expression(0))
                if self.peek().kind == COMMA:
                    self.advance()
                    continue
                break
        self.expect(RPAREN)
        return ("call", name_token.value, arguments)


def parse(text, variables=None):
    """Tokenize and parse an expression in one step."""
    return Parser(tokenize(text, variables)).parse()


# ---------------------------------------------------------------------------
# Evaluation
# ---------------------------------------------------------------------------

def evaluate(node, variables=None):
    """Evaluate an AST, raising ParseError for unknown names or bad maths."""
    variables = variables or {}
    kind = node[0]

    if kind == "number":
        return node[1]

    if kind == "name":
        name = node[1]
        if name in variables:
            return variables[name]
        if name in CONSTANTS:
            return CONSTANTS[name]
        raise ParseError("unknown name {!r}".format(name))

    if kind == "unary":
        value = evaluate(node[2], variables)
        return -value if node[1] == "-" else +value

    if kind == "binary":
        operator = node[1]
        left = evaluate(node[2], variables)
        right = evaluate(node[3], variables)
        return apply_operator(operator, left, right)

    if kind == "call":
        return apply_function(node[1], [evaluate(arg, variables) for arg in node[2]])

    raise ParseError("cannot evaluate node {!r}".format(kind))  # pragma: no cover


def apply_operator(operator, left, right):
    """Apply a binary operator, turning Python errors into ParseErrors."""
    try:
        if operator == "+":
            return left + right
        if operator == "-":
            return left - right
        if operator == "*":
            return left * right
        if operator == "/":
            return left / right
        if operator == "//":
            return left // right
        if operator == "%":
            return left % right
        if operator == "^":
            result = left ** right
            if isinstance(result, complex):
                raise ParseError("{} ** {} is not a real number".format(left, right))
            return result
    except ZeroDivisionError:
        raise ParseError("division by zero")
    except OverflowError:
        raise ParseError("result is too large")
    raise ParseError("unknown operator {!r}".format(operator))  # pragma: no cover


def apply_function(name, arguments):
    """Call a whitelisted maths function with arity checking."""
    if name not in FUNCTIONS:
        raise ParseError("unknown function {!r}".format(name))
    arity, function = FUNCTIONS[name]
    if arity is not None and len(arguments) != arity:
        raise ParseError("{}() takes {} argument(s), got {}".format(
            name, arity, len(arguments)))
    if arity is None and not arguments:
        raise ParseError("{}() needs at least one argument".format(name))
    try:
        return function(*arguments)
    except (ValueError, TypeError) as error:
        raise ParseError("{}(): {}".format(name, error))
    except OverflowError:
        raise ParseError("{}(): result is too large".format(name))


def format_number(value):
    """Print integers without a trailing '.0' and floats compactly."""
    if isinstance(value, float) and value.is_integer() and abs(value) < 1e16:
        return str(int(value))
    if isinstance(value, float):
        return "{:.12g}".format(value)
    return str(value)


def format_tree(node, indent=0):
    """Render the AST as an indented tree for debugging."""
    pad = "  " * indent
    kind = node[0]
    if kind == "number":
        return "{}{}".format(pad, format_number(node[1]))
    if kind == "name":
        return "{}{}".format(pad, node[1])
    if kind == "unary":
        return "{}{} (unary)\n{}".format(pad, node[1], format_tree(node[2], indent + 1))
    if kind == "binary":
        return "{}{}\n{}\n{}".format(
            pad, node[1], format_tree(node[2], indent + 1),
            format_tree(node[3], indent + 1))
    if kind == "call":
        children = "\n".join(format_tree(arg, indent + 1) for arg in node[2])
        return "{}call {}()\n{}".format(pad, node[1], children)
    return pad + repr(node)  # pragma: no cover


def run_self_test():
    """Check tokenizing, precedence, associativity, and error handling."""
    # Basic arithmetic and precedence.
    assert evaluate(parse("1 + 2")) == 3
    assert evaluate(parse("2 + 3 * 4")) == 14
    assert evaluate(parse("(2 + 3) * 4")) == 20
    assert evaluate(parse("10 - 4 - 3")) == 3          # left associative
    assert evaluate(parse("100 / 10 / 2")) == 5.0
    assert evaluate(parse("7 % 4")) == 3

    # Unary minus binds looser than exponent: -2^2 == -4, but (-2)^2 == 4.
    assert evaluate(parse("-2^2")) == -4
    assert evaluate(parse("(-2)^2")) == 4
    assert evaluate(parse("--3")) == 3
    assert evaluate(parse("3 * -2")) == -6

    # Power is right associative: 2^3^2 == 2^9 == 512.
    assert evaluate(parse("2^3^2")) == 512
    assert evaluate(parse("2^3^2")) == evaluate(parse("2^(3^2)"))
    assert evaluate(parse("2**10")) == 1024

    # Numbers in all their forms.
    for text, expected in (("3.5", 3.5), (".5", 0.5), ("2e3", 2000.0),
                           ("1.5e-2", 0.015), ("0", 0)):
        assert evaluate(parse(text)) == expected, text

    # Functions, constants, and nested calls.
    assert evaluate(parse("sqrt(16)")) == 4
    assert evaluate(parse("max(2, 7, 1)")) == 7
    assert evaluate(parse("min(2, 7, 1)")) == 1
    assert evaluate(parse("abs(-5) + round(2.6)")) == 8
    assert round(evaluate(parse("sin(pi / 2)")), 12) == 1
    assert round(evaluate(parse("cos(0)")), 12) == 1
    assert evaluate(parse("hypot(3, 4)")) == 5
    assert evaluate(parse("gcd(12, 18)")) == 6
    assert round(evaluate(parse("log(e)")), 12) == 1

    # Variables, including shadowing the constant-like name 'e'.
    assert evaluate(parse("x * 2 + 1", {"x": 4}), {"x": 4}) == 9
    assert evaluate(parse("e", {"e": 5}), {"e": 5}) == 5
    assert evaluate(parse("2 * x", {"x": 3}), {"x": 3}) == 6
    # Unknown names are errors, not Python's NameError.
    for bad in ("y", "sqrt(y)"):
        try:
            evaluate(parse(bad), {"x": 1})
        except ParseError:
            pass
        else:
            raise AssertionError("expected ParseError for {!r}".format(bad))

    # Syntax errors carry a position and a useful message.
    for bad in ("", "1 +", "(1 + 2", "1 2", "* 3", "max(1,)", "1 + $"):
        try:
            parse(bad)
        except ParseError:
            pass
        else:
            raise AssertionError("expected ParseError for {!r}".format(bad))

    # Runtime problems are reported cleanly.
    for bad, message in (("1/0", "division by zero"), ("nope(1)", "unknown function"),
                         ("sqrt(-1)", "sqrt"), ("max()", "at least one"),
                         ("sqrt(1, 2)", "takes 1 argument")):
        try:
            evaluate(parse(bad))
        except ParseError as error:
            assert message in str(error), (bad, str(error))
        else:
            raise AssertionError("expected ParseError for {!r}".format(bad))

    # The AST has the expected shape: * below +, power below unary.
    tree = parse("1 + 2 * 3")
    assert tree[0] == "binary" and tree[1] == "+"
    assert tree[3] == ("binary", "*", ("number", 2), ("number", 3))
    assert parse("-2^2") == ("unary", "-", ("binary", "^", ("number", 2), ("number", 2)))

    # Tokenizing records source positions.
    tokens = tokenize("12 + x")
    assert tokens[0] == Token(NUMBER, 12, 0)
    assert tokens[1] == Token(OPERATOR, "+", 3)
    assert tokens[2] == Token(NAME, "x", 5)
    assert tokens[3].kind == END

    # Output formatting keeps integers tidy.
    assert format_number(4.0) == "4"
    assert format_number(0.5) == "0.5"
    assert format_number(7) == "7"

    # Every integer expression computes the same as Python's own evaluation
    # of the equivalent (parenthesised) form.
    cases = ["1+2*3-4/2", "(1+2)*(3-4)/2", "2*(3+(4-1))*2", "10//3+2^3"]
    for text in cases:
        mine = evaluate(parse(text))
        expected = eval(text.replace("^", "**"))
        assert mine == expected, (text, mine, expected)

    print("All self-tests passed (tokens, precedence, associativity, errors).")


def main():
    parser = argparse.ArgumentParser(
        description="Parse and evaluate arithmetic expressions."
    )
    parser.add_argument("--expression", "-e", help="expression to evaluate")
    parser.add_argument(
        "--var", action="append", default=[], metavar="NAME=VALUE",
        help="define a variable (repeatable)"
    )
    parser.add_argument(
        "--tree", action="store_true", help="print the abstract syntax tree"
    )
    parser.add_argument(
        "--test", action="store_true", help="run self-tests and exit"
    )
    args = parser.parse_args()

    if args.test:
        run_self_test()
        return 0

    variables = {}
    for pair in args.var:
        if "=" not in pair:
            parser.error("--var expects NAME=VALUE, got {!r}".format(pair))
        name, _, raw = pair.partition("=")
        name = name.strip()
        if not name.isidentifier():
            parser.error("{!r} is not a valid variable name".format(name))
        try:
            variables[name] = evaluate(parse(raw.strip(), variables), variables)
        except ParseError as error:
            parser.error("cannot evaluate {!r}: {}".format(raw.strip(), error))

    text = args.expression
    if text is None:
        text = input("Expression: ")

    try:
        tree = parse(text, variables)
        if args.tree:
            print(format_tree(tree))
            return 0
        print(format_number(evaluate(tree, variables)))
    except ParseError as error:
        print("Error: {}".format(error))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
