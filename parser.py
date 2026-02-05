# parser.py
# =========================================
# AST node definitions + recursive-descent parser
# =========================================


# ---------- AST NODES ----------

class Program:
    def __init__(self, statements):
        self.statements = statements


class Let:
    def __init__(self, name, value):
        self.name = name
        self.value = value


class Number:
    def __init__(self, value):
        self.value = value


class String:
    def __init__(self, value):
        self.value = value


class Var:
    def __init__(self, name):
        self.name = name


class BinOp:
    def __init__(self, left, op, right):
        self.left = left
        self.op = op
        self.right = right


class Call:
    def __init__(self, name, args):
        self.name = name
        self.args = args


# ---------- PARSER ----------

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0
        self.current = tokens[0]

    def advance(self):
        self.pos += 1
        if self.pos < len(self.tokens):
            self.current = self.tokens[self.pos]

    def expect(self, token_type):
        if self.current.type != token_type:
            raise Exception(f"Expected {token_type}, got {self.current.type}")
        self.advance()

    def parse(self):
        statements = []
        while self.current.type != "EOF":
            statements.append(self.statement())
        return Program(statements)

    # ---------- STATEMENTS ----------

    def statement(self):
        if self.current.type == "LET":
            return self.let_statement()
        return self.expression()

    def let_statement(self):
        self.expect("LET")
        if self.current.type != "IDENT":
            raise Exception("Expected identifier after let")
        name = self.current.value
        self.advance()
        self.expect("EQ")
        value = self.expression()
        return Let(name, value)

    # ---------- EXPRESSIONS ----------

    def expression(self):
        node = self.term()
        while self.current.type in ("PLUS", "MINUS"):
            op = self.current.type
            self.advance()
            node = BinOp(node, op, self.term())
        return node

    def term(self):
        node = self.factor()
        while self.current.type in ("STAR", "SLASH"):
            op = self.current.type
            self.advance()
            node = BinOp(node, op, self.factor())
        return node

    def factor(self):
        tok = self.current

        if tok.type == "NUMBER":
            self.advance()
            return Number(tok.value)

        if tok.type == "STRING":
            self.advance()
            return String(tok.value)

        if tok.type == "IDENT":
            name = tok.value
            self.advance()

            # function call
            if self.current.type == "LPAREN":
                self.advance()
                args = []
                if self.current.type != "RPAREN":
                    args.append(self.expression())
                    while self.current.type == "COMMA":
                        self.advance()
                        args.append(self.expression())
                self.expect("RPAREN")
                return Call(name, args)

            return Var(name)

        if tok.type == "LPAREN":
            self.advance()
            expr = self.expression()
            self.expect("RPAREN")
            return expr

        raise Exception(f"Unexpected token: {tok.type}")
