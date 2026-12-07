# Earl Grey Alphabet & Token Reference 🔤🫖

This document serves as the official lexical skeleton for **Earl Grey (`.erg`)**. Every valid keyword, operator, delimiter, and literal defined in `lexer.py` maps to a specific `Token` type listed below.

---

## 1. Reserved Keywords (`KEYWORDS`)

| Lexeme (`.erg`) | Token Type | Meaning / Role in Earl Grey |
| :--- | :--- | :--- |
| `brew` | `BREW` | Variable declaration (also used for brewing values) |
| `boil` | `BOIL` | Built-in standard input (`input()`) |
| `int` | `INT_TYPE_NAME` | Integer type annotation |
| `float` | `FLOAT_TYPE_NAME` | Floating-point type annotation |
| `str` | `STR_TYPE_NAME` | String type annotation |
| `char` | `CHAR_TYPE_NAME` | Single-character type annotation |
| `list` | `LIST_TYPE_NAME` | List type annotation (supports `list::T` nesting) |
| `EMPTY` | `EMPTY` | Null / Void constant |
| `if` | `IF` | Conditional branch start |
| `elif` | `ELIF` | Conditional else-if branch |
| `else` | `ELSE` | Conditional fallback branch |
| `while` | `WHILE` | While-loop construct |
| `for` | `FOR` | For-loop construct |
| `function` | `FUNCTION` | Function declaration |
| `steep` | `STEEP` | Return statement (mandatory even for void functions via `steep EMPTY;`) |
| `poured` | `POURED` | Logical `NOT` operator (`!` is banned because it looks unfriendly) |
| `raise` | `RAISE` | Raises an exception (e.g., `TeaSpilledError`) |

---

## 2. Two-Character Operators

*Note: Two-character operators must always be matched before single-character operators in `tokenize()`.*

| Lexeme | Token Type | Description |
| :--- | :--- | :--- |
| `::` | `DOUBLE_COLON` | Type nesting / generic separator (e.g., `list::list::int`) |
| `==` | `EQUAL` | Equality comparison |
| `++` | `INCREASE_BY_ONE` | Increment by 1 |
| `+=` | `PLUS_WITH_ASSIGN` | Addition assignment |
| `--` | `DECREASE_BY_ONE` | Decrement by 1 |
| `-=` | `MINUS_WITH_ASSIGN` | Subtraction assignment |
| `>=` | `GREATER_EQUAL` | Greater than or equal to |
| `<=` | `SMALLER_EQUAL` | Less than or equal to |

---

## 3. Single-Character Operators & Delimiters

| Lexeme | Token Type | Description |
| :--- | :--- | :--- |
| `=` | `ASSIGN` | Variable assignment |
| `+` | `PLUS` | Addition |
| `-` | `MINUS` | Subtraction |
| `*` | `MULTIPLY` | Multiplication |
| `/` | `DIVIDE` | Division |
| `>` | `GREATER` | Greater than *(recommended addition)* |
| `<` | `SMALLER` | Less than *(recommended addition)* |
| `;` | `SEMICOLON` | Statement terminator |
| `,` | `COMMA` | Element / argument separator |
| `(` | `LEFT_PAREN` | Left parenthesis |
| `)` | `RIGHT_PAREN` | Right parenthesis |
| `{` | `LEFT_CUR_BRACE` | Left curly brace (block start) |
| `}` | `RIGHT_CUR_BRACE` | Right curly brace (block end) |
| `[` | `LEFT_SQUARE_BRACKET` | Left square bracket (list start) |
| `]` | `RIGHT_SQUARE_BRACKET` | Right square bracket (list end) |

---

## 4. Identifiers, Comments & Special Tokens

| Category | Rule / Format | Token Type | Notes |
| :--- | :--- | :--- | :--- |
| **User-defined Names** | `[a-zA-Z_][a-zA-Z0-9_]*` | `CUSTOMIZED_NAME` | Variable and function names (dashes `-` are not allowed) |
| **Single-line Comment** | `// ...` | *(Ignored)* | Skipped until `\n` or EOF; block comments `/* */` are not supported |
| **Whitespace** | Spaces, `\t`, `\r`, `\n` | *(Ignored)* | Advances `pointer` (and increments `line` on `\n`) |
| **End of File** | End of source string | `EOF` | Appended automatically at the end of the token stream (`value=None`) |

---

## 5. Upcoming Literals (Next Steps)

- [ ] **Numbers**: `INT_LITERAL` (e.g., `42`) and `FLOAT_LITERAL` (e.g., `98.5`)
- [ ] **Strings**: `STR_LITERAL` (double quotes `"..."` only)
- [ ] **Characters**: `CHAR_LITERAL` (single quotes `'c'` strictly enforced to 1 character)