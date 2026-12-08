# EarlGreyInterpreter 🫖

> **Your Daily Cup O'Tea** ☕

A statically-typed, British-tea-themed programming language (**`.erg`**) and tree-walking interpreter built from scratch in Python. Designed with clean syntax, strict type safety, Hindley-Milner style type inference, and just the right amount of afternoon-tea charm.

Check out the [developer's note](./NOTES.md) for Earl Grey stories!

---

## ✨ Features

- **Tea-Inspired Syntax**: Declare variables with `brew`, return values with `steep`, output with `serve()`, and represent null/void with `EMPTY`.
- **Strict Lexical Rules**:
  - Single quotes (`'a'`) are strictly reserved for `char` literals (*pronounced **ch-ar**, NOT "car" — tea leaves get charred, not driven* 😼); multi-character or empty single quotes trigger an immediate lexical error.
  - Double quotes (`"hello"`) are used for `str` literals.
  - Supports single-line comments (`//`) only.
- **Structured Control Flow**: Clean C-style curly braces `{}` for `if` / `elif` / `else`, `while`, and `for` loops.
- **Explicit Function Exits**: Every function must conclude with a `steep` statement—even `void` functions are required to explicitly `steep EMPTY;`.
- **Static Type Inference**: Supports both explicit type annotations (`brew int x = 1;`) and automatic type deduction (`brew x = 1;`).

---

## 🍵 A Taste of Earl Grey (`.erg`)

```text
// Boil water first (user input) & brew variables
brew str guest = boil("Who is joining for tea? ");
brew int num = 1;
brew float temp = 98.5;
brew char grade = 'A';

// Lists: homogeneous (supports OCaml-style recursive nesting!) or heterogeneous
brew list::int ratings = [5, 4, 5];
brew list::list::int teaMatrix = [[1, 2], [3, 4]];
brew list teaBag = ["Earl Grey", 250, 'S'];

// Control flow with curly braces
if (num == 1) {
    serve("Ready to go!");
} elif (num == 2) {
    raise TeaSpilledError("Num cannot be 2!");
} else {
    while (num < 5) {
        num++;
    }
    guest = EMPTY;
}

// Functions always finish with 'steep'
function greet(person) {
    serve(person);
    steep EMPTY;
}
```

---

## 📖 Language Syntax Reference

| Construct | Earl Grey Syntax | Description / Rules |
| :--- | :--- | :--- |
| **Variable Declaration** | `brew int x = 1;` <br> `brew x = 1;` | Declares a variable with an explicit type or relies on static type inference. |
| **Primitive Types** | `int`, `float`, `str`, `char`, `void` | Built-in static types supported by the type checker. |
| **Lists & Generics** | `brew list::int a = [1, 2];` <br> `brew list::list::int m = [[1], [2]];` <br> `brew list b = [1, "tea"];` | Typed lists (`list::T`) support recursive nesting and enforce homogeneous elements; untyped `list` allows mixed types. (Developer's favorite feature 🐻) |
| **Literals** | `42`, `3.14`, `"tea"`, `'c'`, `EMPTY` | Double quotes `""` for strings; single quotes `''` strictly for single characters; `EMPTY` acts as `null` / `void`. |
| **Control Flow** | `if (...) { ... } elif (...) { ... } else { ... }` | Uses C-style curly braces `{}` for conditional blocks. |
| **Loops** | `while (...) { ... }` <br> `for (...) { ... }` | Standard loop constructs enclosed in `{}`. |
| **Functions & Return** | `function name(arg) { ... steep val; }` | Functions exit via `steep`. Even `void` functions must explicitly end with `steep EMPTY;`. |
| **Built-in I/O** | `boil("prompt");` <br> `serve(expr);` | `boil()` reads standard user input as `str`; `serve()` prints values to standard output. |
| **Exceptions** | `raise TeaSpilledError("msg");` | Raises a runtime or lexical error when invalid operations occur. |
| **Comments** | `// single-line comment` | Supports `//` only; block comments (`/* */`) are not supported. |

---

## 🏗️ Interpreter Architecture

This interpreter executes `.erg` source code through a 5-stage pipeline without lowering to assembly or bytecode:

1. **Lexer (`lexer.py`)**: Tokenizes raw `.erg` source text into structured tokens while enforcing strict literal rules and tracking line numbers.
2. **Parser (`parser.py`)**: Parses the token stream into an Abstract Syntax Tree (AST).
3. **Substitution (`substitution.py`)**: Manages type variable bindings and applies type substitutions across environments and expressions.
4. **Type Inference (`type_infer.py`)**: Performs static type checking and constraint solving before execution to catch mismatches early.
5. **Evaluator (`eval.py`)**: Walks the validated AST to execute the program and produce runtime output.

---

## 🔍 Stage 1: Lexical Analysis (`lexer.py`)

The lexical analyzer (`Lexer`) scans raw `.erg` source code character by character and converts it into a clean stream of `Token` objects (each recording its token type, literal value, and line number) while filtering out whitespace and `//` comments.

### Quick Example
```python
from lexer import Lexer

code = '''
brew list::list::int teaMatrix = [[1, 2], [3, 4]];
brew char grade = 'A';
'''

tokens = Lexer(code).tokenize()
for token in tokens:
    print(token)
```

### Sample Output
```text
Token(BREW, 'brew', line=2)
Token(LIST_TYPE_NAME, 'list', line=2)
Token(DOUBLE_COLON, '::', line=2)
Token(LIST_TYPE_NAME, 'list', line=2)
Token(DOUBLE_COLON, '::', line=2)
Token(INT_TYPE_NAME, 'int', line=2)
Token(CUSTOMIZED_NAME, 'teaMatrix', line=2)
...
Token(CHAR_LITERAL, 'A', line=3)
Token(SEMICOLON, ';', line=3)
Token(EOF, None, line=4)
```

👉 Check out [`ALPHABET.md`](ALPHABET.md) for the full mapping of keywords, operators, and token types.

---

## 🗺️ Roadmap

- [x] Language specification & syntax design
- [x] Lexer (`lexer.py`)
- [ ] Parser & AST definitions (`parser.py`, `ast_nodes.py`)
- [ ] Type Substitution & Type Inference engine (`substitution.py`, `type_infer.py`)
- [ ] Tree-walking Evaluator (`eval.py`)
- [ ] Built-in error reporting (`TeaSpilledError`)


## 🗺️ Roadmap

- [x] Language specification & syntax design
- [ ] Lexer (`lexer.py`)
- [ ] Parser & AST definitions (`parser.py`, `ast_nodes.py`)
- [ ] Type Substitution & Type Inference engine (`substitution.py`, `type_infer.py`)
- [ ] Tree-walking Evaluator (`eval.py`)
- [ ] Built-in error reporting (`TeaSpilledError`)

---

## 📄 License

MIT License — feel free to brew your own fork! 🫖
