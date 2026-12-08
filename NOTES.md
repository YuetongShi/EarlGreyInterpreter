# Developer Notes & Dev Log 🫖

## Why Earl Grey? (A Personal Vendetta Against Coffee)

As a die-hard black tea lover, the fact that Java is named after coffee leaves me completely speechless — I have to try so hard not to roll my eyes every time I think about it. To make matters worse, during graduation season, I simply had enough of endless "coffee chats." As someone who doesn't even drink coffee, I didn't want to take another sip of it — not even in my code. So, building a language dedicated to my daily cup of Earl Grey felt like the only right thing to do. As for the `.erg` file extension? It sounds just like the awkward *"ehh... g..."* noise a STEM student makes when put on the spot.

## Design Philosophy: The Best of Both Worlds (With Zero Fluff)

The syntax of Earl Grey comes directly from my daily frustrations with both Python and Java:

- **Variables (`brew`)**: Python doesn't require variable declarations, which makes it super easy to lose track of what variables you actually created earlier. Java, on the other hand, forces strict type declarations everywhere and feels way too rigid. Using `brew` gives you a clear signal whenever a new variable is born, while letting type inference do the heavy lifting when you want it to.
- **Lists (`list` vs. `list::type`)**: Python's lists are great to use, until you forget what type of data you put inside them. Java's lists are overly strict about matching types and clunky to work with. So, I kept both—use `list` when you want to mix things up, and `list::int` when you want to keep things strictly in order.
- **No Boilerplate (`main`)**: I hate unnecessary boilerplate. C and Java are famous for making you write a whole paragraph just to print "Hello, World!" Earl Grey skips the mandatory `main` function completely—just write your code and run it.
- **Functions (`steep`)**: In Python, it's way too easy to forget what a function takes in or spits out. In Java, you're locked into rigid return types and can't easily return different things. In Earl Grey, parameters don't force strict types, and `void` functions aren't allowed to just drift off—every function must explicitly finish by returning `EMPTY` via `steep EMPTY;`.

---

## 🛠️ Dev Log & Bugs Squashed

### Stage 1: Language Design & Setup
- **Decision**: Switched `if` / `elif` / `else` blocks from `endif` to curly braces `{}` to match `while` and `for` loops. Much cleaner to read when nested!
- **Decision**: Added `boil()` for user input to complete the tea-brewing lifecycle (`boil` $\rightarrow$ `brew` $\rightarrow$ `steep` $\rightarrow$ `serve`).

### Stage 2: Tackling `lexer.py` (Baby Steps!)
- **The Panic Moment**: At first, looking at a big wall of lexer code all at once gave me a massive headache. So I hit the brakes, broke down what a lexer actually takes in (raw text) and spits out (a list of tokens), and decided to build it piece by piece instead of swallowing the whole thing at once.
- **First Milestone**: Created `TeaSpilledError`, the `Token` class, and the `KEYWORDS` dictionary (making sure to include `boil` and clear type names like `INT_TYPE_NAME`). Taking it one step at a time feels way better!
- **Why `brew` Exists**: While writing `Lexer` in Python, I found myself writing tons of comments just to keep track of variables! Without PyCharm's highlights, you can't even tell at a glance where a variable first showed up, or whether it's a parameter or a local variable! This exact frustration is the living proof of why Earl Grey requires `brew` (and optional static types) when declaring variables.
- **Two-Character Operators First**: The lexer always checks two-character operators (like `::`, `==`, `++`, `<=`) before single-character ones (`:`, `=`, `+`, `<`). Once execution reaches the single-character checks, all two-character possibilities have already been ruled out—meaning we don't even need to look ahead again!
---
### Stage 2.5: Writing Unit Tests with `pytest`
- **Catching a Bug in the Test Itself**: While writing parameterized tests in `lexer_test.py`, my test case `"brew char c = 'a;"` failed—not because `lexer.py` was broken, but because the test expected `"Unterminated character literal"`, but the raising is not in a loop, it only checks whether it is immediately followd by a `\n` or `\0`, when `a` appears right after it `;` actually triggered `"Single quotes only allow one character"` first! Fixed the test input to `"brew char c = '"` to hit the true EOF boundary, and all tests passed cleanly.
---
*(More stories and bugs coming soon as `parser.py` gets built...)*
