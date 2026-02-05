# bytecode.py
# =========================================
# Bytecode definitions + GC-managed objects
# =========================================


# ---------- GC BASE OBJECT ----------

class HeapObject:
    def __init__(self):
        self.marked = False


# ---------- OPCODES ----------

LOAD_CONST = 1
LOAD_NAME  = 2
STORE_NAME = 3

ADD = 4
SUB = 5
MUL = 6
DIV = 7

CALL = 8
RETURN = 9


# ---------- CODE OBJECT ----------

class Code:
    def __init__(self):
        self.instructions = []
        self.constants = []
        self.names = []

    def add_const(self, value):
        self.constants.append(value)
        return len(self.constants) - 1

    def add_name(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def emit(self, opcode, arg=None):
        self.instructions.append((opcode, arg))


# ---------- FUNCTION OBJECT (GC-MANAGED) ----------

class Function(HeapObject):
    def __init__(self, code, params, env):
        super().__init__()
        self.code = code
        self.params = params
        self.env = env
