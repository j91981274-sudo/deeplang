# vm.py
# =========================================
# Bytecode Virtual Machine
# - Safe execution (step limit)
# - Correct stack discipline
# - Builtin print()
# =========================================

from bytecode import (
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


class Environment:
    def __init__(self, parent=None):
        self.values = {}
        self.parent = parent

    def get(self, name):
        if name in self.values:
            return self.values[name]
        if self.parent:
            return self.parent.get(name)
        raise Exception(f"Undefined variable '{name}'")

    def set(self, name, value):
        self.values[name] = value


class Frame:
    def __init__(self, code, env):
        self.code = code
        self.env = env
        self.ip = 0
        self.stack = []


class VM:
    def __init__(self):
        self.global_env = Environment()
        self.frames = []
        self.steps = 0
        self.max_steps = 10000

        # built-in functions
        self.global_env.set("print", self._builtin_print)

    def _builtin_print(self, value):
        print(value)
        return value

    def run_code(self, code):
        self.frames.append(Frame(code, self.global_env))

        while True:
            self.steps += 1
            if self.steps > self.max_steps:
                self.steps = 0
                raise Exception("Execution limit exceeded")

            frame = self.frames[-1]

            if frame.ip >= len(frame.code.instructions):
                self.frames.pop()
                self.steps = 0
                return None

            opcode, arg = frame.code.instructions[frame.ip]
            frame.ip += 1

            # ---------- LOAD / STORE ----------

            if opcode == LOAD_CONST:
                frame.stack.append(frame.code.constants[arg])

            elif opcode == LOAD_NAME:
                name = frame.code.names[arg]
                frame.stack.append(frame.env.get(name))

            elif opcode == STORE_NAME:
                name = frame.code.names[arg]
                frame.env.set(name, frame.stack.pop())

            # ---------- ARITHMETIC ----------

            elif opcode == ADD:
                b = frame.stack.pop()
                a = frame.stack.pop()
                frame.stack.append(a + b)

            elif opcode == SUB:
                b = frame.stack.pop()
                a = frame.stack.pop()
                frame.stack.append(a - b)

            elif opcode == MUL:
                b = frame.stack.pop()
                a = frame.stack.pop()
                frame.stack.append(a * b)

            elif opcode == DIV:
                b = frame.stack.pop()
                a = frame.stack.pop()
                frame.stack.append(a / b)

            # ---------- FUNCTION CALL ----------

            elif opcode == CALL:
                fn = frame.stack.pop()
                arg_count = 1  # current language supports 1 arg for builtins
                args = [frame.stack.pop() for _ in range(arg_count)][::-1]

                if callable(fn):
                    result = fn(*args)
                    frame.stack.append(result)
                else:
                    raise Exception("Only built-in functions are callable")

            # ---------- RETURN ----------

            elif opcode == RETURN:
                result = frame.stack[-1] if frame.stack else None
                self.frames.pop()
                self.steps = 0
                return result

            else:
                raise Exception(f"Unknown opcode {opcode}")
