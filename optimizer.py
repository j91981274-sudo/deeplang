# optimizer.py
# =========================================
# AST optimizer
# - Constant folding
# - Safe (no semantic changes)
# =========================================

from parser import (
    Program,
    Let,
    Number,
    String,
    Var,
    BinOp,
    Call,
)


class Optimizer:
    def optimize(self, node):
        method = getattr(self, f"opt_{type(node).__name__}", None)
        if method:
            return method(node)
        return node

    # ---------- TOP LEVEL ----------

    def opt_Program(self, node):
        node.statements = [self.optimize(s) for s in node.statements]
        return node

    def opt_Let(self, node):
        node.value = self.optimize(node.value)
        return node

    # ---------- EXPRESSIONS ----------

    def opt_BinOp(self, node):
        node.left = self.optimize(node.left)
        node.right = self.optimize(node.right)

        if isinstance(node.left, Number) and isinstance(node.right, Number):
            a = node.left.value
            b = node.right.value

            if node.op == "PLUS":
                return Number(a + b)
            if node.op == "MINUS":
                return Number(a - b)
            if node.op == "STAR":
                return Number(a * b)
            if node.op == "SLASH":
                return Number(a / b)

        return node

    def opt_Call(self, node):
        node.args = [self.optimize(a) for a in node.args]
        return node

    def opt_Number(self, node):
        return node

    def opt_String(self, node):
        return node

    def opt_Var(self, node):
        return node

