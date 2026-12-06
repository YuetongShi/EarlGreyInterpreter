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
    "brew": "BREW",
    "boil": "BOIL",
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
    "steep": "STEEP",
    "raise": "RAISE",
}

# The lexer class to walk through the source code character by character
class Lexer:
    def __init__(self, source):
        self.source = source  # Raw .erg source code string
        self.pointer = 0          # Current character index
        self.line = 1         # Current line number

    def peek(self):
        # Look at the current character without moving forward, returns the current char
        if self.pointer >= len(self.source):
            return "\0"     # The end of the file, at the last char if pointer + 1 = length
        return self.source[self.pointer]

    def go_forward(self):
        # Consume the current character and move forward by one step, returns the old charater
        current_char = self.peek()
        self.pointer += 1
        if current_char == "\n":    # A new line
            self.line += 1
        return current_char