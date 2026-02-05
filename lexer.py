# lexer.py
# =========================================
# Turns source code into tokens
# =========================================


class Token:
    def __init__(self, t, v=None):
        self.type = t
        self.value = v

    def __repr__(self):
        return f"Token({self.type}, {self.value})"


# IMPORTANT:
# Builtins like `print` are NOT keywords.
# They are identifiers.
KEYWORDS = {
    "let",
    "fn",
    "return",
    "if",
    "else",
    "while",
}


SINGLE_CHAR_TOKENS = {
    "+": "PLUS",
    "-": "MINUS",
    "*": "STAR",
    "/": "SLASH",
    "(": "LPAREN",
    ")": "RPAREN",
    "{": "LBRACE",
    "}": "RBRACE",
    ",": "COMMA",
    "=": "EQ",
}


class Lexer:
    def __init__(self, source):
        self.src = source
        self.pos = 0
        self.current = source[0] if source else None

    def advance(self):
        self.pos += 1
        if self.pos < len(self.src):
            self.current = self.src[self.pos]
        else:
            self.current = None

    def tokenize(self):
        tokens = []

        while self.current is not None:

            # whitespace
            if self.current.isspace():
                self.advance()
                continue

            # number
            if self.current.isdigit():
                num = ""
                while self.current and self.current.isdigit():
                    num += self.current
                    self.advance()
                tokens.append(Token("NUMBER", int(num)))
                continue

            # string
            if self.current == '"':
                self.advance()
                s = ""
                while self.current and self.current != '"':
                    s += self.current
                    self.advance()
                if self.current != '"':
                    raise Exception("Unterminated string literal")
                self.advance()
                tokens.append(Token("STRING", s))
                continue

            # identifier / keyword
            if self.current.isalpha() or self.current == "_":
                ident = ""
                while self.current and (self.current.isalnum() or self.current == "_"):
                    ident += self.current
                    self.advance()

                if ident in KEYWORDS:
                    tokens.append(Token(ident.upper()))
                else:
                    tokens.append(Token("IDENT", ident))
                continue

            # operators / punctuation
            if self.current in SINGLE_CHAR_TOKENS:
                tokens.append(Token(SINGLE_CHAR_TOKENS[self.current]))
                self.advance()
                continue

            raise Exception(f"Illegal character: {self.current}")

        tokens.append(Token("EOF"))
        return tokens
