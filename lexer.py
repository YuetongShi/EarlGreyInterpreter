# A lexer Receives a string as an input (The whole.erg file ending with EOF), print out a list of tuples
# Each list contains type name, value and index of line. Example output: [Token("BREW", "brew",1)]

# Custom error for Earl Grey
class TeaSpilledError(Exception):
    def __init__(self, message, line):
        # Format the error message with the line number
        super().__init__(f"[TeaSpilledError] Line {line}: {message}")
        self.line = line


# Token structure (maps each word with a fixed symbol)
class Token:
    def __init__(self, token_type, value, line):
        self.type = token_type    # e.g., "BREW", "INT", "STEEP"
        self.value = value        # e.g., "brew", 123, "num"
        self.line = line          # Line number in the source code

    def __repr__(self):
        # Makes print(token) look clean and readable
        return f"Token({self.type}, {repr(self.value)}, line={self.line})"


# Reserved keywords lookup dictionary
KEYWORDS = {
    "brew": "BREW",     # Indicates print
    "boil": "BOIL",     # Indicates input
    "int": "INT_TYPE_NAME",
    "float": "FLOAT_TYPE_NAME",
    "str": "STR_TYPE_NAME",
    "char": "CHAR_TYPE_NAME",
    "list": "LIST_TYPE_NAME",
    "EMPTY": "EMPTY",
    "if": "IF",
    "elif": "ELIF",
    "else": "ELSE",
    "while": "WHILE",
    "for": "FOR",
    "function": "FUNCTION",
    "steep": "STEEP",   # Indicates return
    "poured": "POURED", # Indicates not, no ! in Earl Grey, because ! looks unfriendly
    "raise": "RAISE",
}

# The lexer class to walk through the source code character by character
class Lexer:
    def __init__(self, source):
        self.source = source  # Raw .erg source code string
        self.pointer = 0          # Current character index, start from 0, last index is len(self.source) - 1
        self.line = 1         # Current line number

    def peek(self):
        # Look at the current character without moving forward, returns the current char
        if self.pointer >= len(self.source):
            return "\0"     # The end of the file, at the last char if pointer + 1 = length
        return self.source[self.pointer]

    def peek_next(self):
        # Look at the next character ahead of the current one without moving forward
        if self.pointer + 1 >= len(self.source):    # Current letter is the last char when = occurs
            return "\0"
        return self.source[self.pointer + 1]

    def go_forward(self):
        # Consume the current character and move forward by one step, returns the old character
        current_char = self.peek()
        self.pointer += 1
        if current_char == "\n":    # A new line
            self.line += 1
        return current_char

    def read_word(self):
        # Read a full word including letters, digits, or underscores, dash not allowed
        start_index = self.pointer
        while self.peek().isalnum() or self.peek() == "_":
            # Stops when space or other characters are detected
            self.go_forward()

        word = self.source[start_index:self.pointer]
        # Check if it's a reserved keyword; otherwise, it's a variable/function name: customized name
        token_type = KEYWORDS.get(word, "CUSTOMIZED_NAME")
        return Token(token_type, word, self.line)

    def read_number(self):
        # Read an integer or floating-point number, start from digit
        # Only triggers when a digit is detected
        start_index = self.pointer
        has_dot = False

        # Only one dot is allowed
        while self.peek().isdigit() or (self.peek() == "." and not has_dot and self.peek_next().isdigit()):
            if self.peek() == ".":
                has_dot = True
            self.go_forward()

        raw_num = self.source[start_index:self.pointer]

        if has_dot:
            return Token("FLOAT_LITERAL", float(raw_num), self.line)
        return Token("INT_LITERAL", int(raw_num), self.line)

    def read_string(self):
        # Read a double-quoted string literal: "..."
        start_line = self.line
        self.go_forward()  # Consume the opening '"'
        start_index = self.pointer

        while self.peek() != '"' and self.peek() != "\0":
            self.go_forward()

        if self.peek() == "\0":
            raise TeaSpilledError("Unterminated string literal", start_line)

        text = self.source[start_index:self.pointer]
        self.go_forward()  # Consume the closing '"'
        return Token("STR_LITERAL", text, start_line)

    def read_char(self):
        # Read a single-quoted character literal: 'c' (strictly 1 character!)
        # Only triggers when a single quote is detected
        start_line = self.line
        self.go_forward()  # Consume the opening single quote

        # Already moved to the next quote
        if self.peek() == "\0" or self.peek() == "\n":
            # Determines the case that the line or code ends immediately after a single quote
            raise TeaSpilledError("Unterminated character literal", start_line)

        if self.peek() == "'":
            raise TeaSpilledError("Character literal cannot be empty", start_line)

        char_value = self.go_forward()  # Consume the single character

        if self.peek() != "'":
            # As long as it does not terminate immediately after one character
            raise TeaSpilledError("Single quotes only allow one character (use double quotes for strings)", start_line)

        self.go_forward()  # Consume the closing "'"
        return Token("CHAR_LITERAL", char_value, start_line)

    def tokenize(self):
        # Main loop: scan the entire source string and return a list of Tokens
        tokens = []

        while self.pointer < len(self.source):
            current_char = self.peek()

            # 1. Skip spaces, tabs, and newlines
            if current_char.isspace():
                self.go_forward()   # Ignore and go to the next character
                continue

            # 2. Numbers, including int and float
            if current_char.isdigit():      # A number is detected
                tokens.append(self.read_number())

            # Strings ("...") and single characters ('c')
            elif current_char == '"':       # Double quote is detected
                tokens.append(self.read_string())
            elif current_char == "'":       # Single quote is detected
                tokens.append(self.read_char())

            # 3. Keywords or variable names
            elif current_char.isalpha() or current_char == "_":     # A letter is detected
                tokens.append(self.read_word())

            # 4. Single-line comments: // (must be before '/')
            elif current_char == "/" and self.peek_next() == "/":
                while self.peek() != "\n" and self.peek() != "\0":
                    self.go_forward()
                continue

            # 5. Two-character operators (must be BEFORE single-character ones!)
            elif current_char == ":" and self.peek_next() == ":":
                self.go_forward()
                self.go_forward()
                tokens.append(Token("DOUBLE_COLON", "::", self.line))
            elif current_char == "=" and self.peek_next() == "=":
                self.go_forward()
                self.go_forward()
                tokens.append(Token("EQUAL", "==", self.line))
            elif current_char == "+" and self.peek_next() == "+":
                self.go_forward()
                self.go_forward()
                tokens.append(Token("INCREASE_BY_ONE", "++", self.line))
            elif current_char == "+" and self.peek_next() == "=":
                self.go_forward()
                self.go_forward()
                tokens.append(Token("PLUS_WITH_ASSIGN", "+=", self.line))
            elif current_char == "-" and self.peek_next() == "-":
                self.go_forward()
                self.go_forward()
                tokens.append(Token("DECREASE_BY_ONE", "--", self.line))
            elif current_char == "-" and self.peek_next() == "=":
                self.go_forward()
                self.go_forward()
                tokens.append(Token("MINUS_WITH_ASSIGN", "-=", self.line))
            elif current_char == ">" and self.peek_next() == "=":
                self.go_forward()
                self.go_forward()
                tokens.append(Token("GREATER_EQUAL", ">=", self.line))
            elif current_char == "<" and self.peek_next() == "=":
                self.go_forward()
                self.go_forward()
                tokens.append(Token("SMALLER_EQUAL", "<=", self.line))

            # 6. Single-character operators
            elif current_char == "+":
                tokens.append(Token("PLUS", self.go_forward(), self.line))
            elif current_char == "-":
                tokens.append(Token("MINUS", self.go_forward(), self.line))
            elif current_char == "*":
                tokens.append(Token("MULTIPLY", self.go_forward(), self.line))
            elif current_char == "/":
                tokens.append(Token("DIVIDE", self.go_forward(), self.line))
            elif current_char == "=":
                tokens.append(Token("ASSIGN", self.go_forward(), self.line))
            elif current_char == ";":
                tokens.append(Token("SEMICOLON", self.go_forward(), self.line))
            elif current_char == ",":
                tokens.append(Token("COMMA", self.go_forward(), self.line))
            elif current_char == "(":
                tokens.append(Token("LEFT_PAREN", self.go_forward(), self.line))
            elif current_char == ")":
                tokens.append(Token("RIGHT_PAREN", self.go_forward(), self.line))
            elif current_char == "{":
                tokens.append(Token("LEFT_CUR_BRACE", self.go_forward(), self.line))
            elif current_char == "}":
                tokens.append(Token("RIGHT_CUR_BRACE", self.go_forward(), self.line))
            elif current_char == "[":
                tokens.append(Token("LEFT_SQUARE_BRACKET", self.go_forward(), self.line))
            elif current_char == "]":
                tokens.append(Token("RIGHT_SQUARE_BRACKET", self.go_forward(), self.line))
            elif current_char == ">":
                self.go_forward()
                tokens.append(Token("GREATER", ">", self.line))
            elif current_char == "<":
                self.go_forward()
                tokens.append(Token("SMALLER", "<", self.line))

            # 7. Anything else triggers an error
            else:
                raise TeaSpilledError(f"Unexpected character '{current_char}'", self.line)

        tokens.append(Token("EOF", None, self.line))
        return tokens