import pytest
from lexer import Lexer, TeaSpilledError


# Helper function to extract (type, value) pairs for cleaner assertions
def get_token_pairs(source_code):
    tokens = Lexer(source_code).tokenize()
    return [(tok.type, tok.value) for tok in tokens]


def test_keywords_and_tea_lifecycle():
    """Verify core Earl Grey keywords: boil, brew, steep, poured, and EMPTY."""
    code = 'brew str guest = boil("Who wants tea?"); poured steep EMPTY;'
    expected = [
        ("BREW", "brew"),
        ("STR_TYPE_NAME", "str"),
        ("CUSTOMIZED_NAME", "guest"),
        ("ASSIGN", "="),
        ("BOIL", "boil"),
        ("LEFT_PAREN", "("),
        ("STR_LITERAL", "Who wants tea?"),
        ("RIGHT_PAREN", ")"),
        ("SEMICOLON", ";"),
        ("POURED", "poured"),
        ("STEEP", "steep"),
        ("EMPTY", "EMPTY"),
        ("SEMICOLON", ";"),
        ("EOF", None),
    ]
    assert get_token_pairs(code) == expected


def test_nested_list_generics():
    """Verify OCaml-style recursive list::list::int tokenization."""
    code = "brew list::list::int matrix = [[1, 2], [3, 4]];"
    expected = [
        ("BREW", "brew"),
        ("LIST_TYPE_NAME", "list"),
        ("DOUBLE_COLON", "::"),
        ("LIST_TYPE_NAME", "list"),
        ("DOUBLE_COLON", "::"),
        ("INT_TYPE_NAME", "int"),
        ("CUSTOMIZED_NAME", "matrix"),
        ("ASSIGN", "="),
        ("LEFT_SQUARE_BRACKET", "["),
        ("LEFT_SQUARE_BRACKET", "["),
        ("INT_LITERAL", 1),
        ("COMMA", ","),
        ("INT_LITERAL", 2),
        ("RIGHT_SQUARE_BRACKET", "]"),
        ("COMMA", ","),
        ("LEFT_SQUARE_BRACKET", "["),
        ("INT_LITERAL", 3),
        ("COMMA", ","),
        ("INT_LITERAL", 4),
        ("RIGHT_SQUARE_BRACKET", "]"),
        ("RIGHT_SQUARE_BRACKET", "]"),
        ("SEMICOLON", ";"),
        ("EOF", None),
    ]
    assert get_token_pairs(code) == expected


def test_two_char_vs_single_char_operators_and_comments():
    """Verify two-character operators take priority over single-character ones, and // comments are skipped."""
    code = """
    // Steep the tea properly
    brew int x = 10;
    x++;
    x += 5;
    x--;
    x -= 2;
    if (x >= 10 == 1) {
        x = x + 1 - 1 * 2 / 2;
    }
    """
    pairs = get_token_pairs(code)
    assert ("INCREASE_BY_ONE", "++") in pairs
    assert ("PLUS_WITH_ASSIGN", "+=") in pairs
    assert ("DECREASE_BY_ONE", "--") in pairs
    assert ("MINUS_WITH_ASSIGN", "-=") in pairs
    assert ("GREATER_EQUAL", ">=") in pairs
    assert ("EQUAL", "==") in pairs
    # Ensure comment text never leaks into tokens
    assert all("Steep" not in str(val) for _, val in pairs)


def test_numbers_and_line_tracking():
    """Verify int vs float distinction and accurate multi-line tracking."""
    code = "brew int a = 42;\nbrew float temp = 98.5;\nbrew char grade = 'A';"
    tokens = Lexer(code).tokenize()

    assert tokens[4].type == "INT_LITERAL" and tokens[4].value == 42 and tokens[4].line == 1
    assert tokens[10].type == "FLOAT_LITERAL" and tokens[10].value == 98.5 and tokens[10].line == 2
    assert tokens[16].type == "CHAR_LITERAL" and tokens[16].value == "A" and tokens[16].line == 3


@pytest.mark.parametrize(
    "bad_code, expected_error_snippet",
    [
        ("brew char c = '';", "cannot be empty"),                  # Empty single quotes
        ("brew char c = 'ab';", "only allow one character"),       # Multi-char in single quotes
        ("brew char c = '", "Unterminated character literal"),   # Unclosed char
        ('brew str s = "unclosed;', "Unterminated string literal"),# Unclosed string
        ("if (!ready) {}", "Unexpected character '!'"),            # Banned '!' operator
    ],
)
def test_tea_spilled_errors(bad_code, expected_error_snippet):
    """Verify invalid syntax raises TeaSpilledError with helpful messages."""
    with pytest.raises(TeaSpilledError) as exc_info:
        Lexer(bad_code).tokenize()
    assert expected_error_snippet in str(exc_info.value)