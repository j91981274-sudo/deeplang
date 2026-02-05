# compiler.py
# =========================================
# Compiles AST into bytecode
# =========================================

from bytecode import (
    Code,
    LOAD_CONST,
    LOAD_NAME,
    STORE_NAME,
    ADD,
    SUB,
    MUL,
    DIV,
    CALL,
    RETURN,
)

from parser import (
    Program,
    Let,
    Number,
    String,
    Var,
    BinOp,
    Call,
)


class Compiler:
    def __init__(self):
        self.code = Code()

    def compile(self, node):
        method = getattr(self, f"c_{type(node).__name__}", None)
        if not method:
            raise Exception(f"No compiler method for {type(node).__name__}")
        method(node)
        return self.code

    # ---------- TOP LEVEL ----------

    def c_Program(self, node):
        for stmt in node.statements:
            self.compile(stmt)
        self.code.emit(RETURN)

    def c_Let(self, node):
        self.compile(node.value)
        name_index = self.code.add_name(node.name)
        self.code.emit(STORE_NAME, name_index)

    # ---------- EXPRESSIONS ----------

    def c_Number(self, node):
        const_index = self.code.add_const(node.value)
        self.code.emit(LOAD_CONST, const_index)

    def c_String(self, node):
        const_index = self.code.add_const(node.value)
        self.code.emit(LOAD_CONST, const_index)

    def c_Var(self, node):
        name_index = self.code.add_name(node.name)
        self.code.emit(LOAD_NAME, name_index)

    def c_BinOp(self, node):
        self.compile(node.left)
        self.compile(node.right)

        if node.op == "PLUS":
            self.code.emit(ADD)
        elif node.op == "MINUS":
            self.code.emit(SUB)
        elif node.op == "STAR":
            self.code.emit(MUL)
        elif node.op == "SLASH":
            self.code.emit(DIV)
        else:
            raise Exception(f"Unknown binary operator {node.op}")

    def c_Call(self, node):
        # compile arguments first
        for arg in node.args:
            self.compile(arg)

        # load function by name
        name_index = self.code.add_name(node.name)
        self.code.emit(LOAD_NAME, name_index)

        # CALL opcode
        self.code.emit(CALL)
