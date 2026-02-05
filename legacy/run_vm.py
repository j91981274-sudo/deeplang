# run_vm.py

from bytecode import *
from vm import VM

code = Code()

# constants
c2 = code.add_const(2)
c3 = code.add_const(3)

# name
x = code.add_name("x")

# bytecode
code.emit(LOAD_CONST, c2)
code.emit(LOAD_CONST, c3)
code.emit(ADD)
code.emit(STORE_NAME, x)
code.emit(LOAD_NAME, x)
code.emit(RETURN)

vm = VM(code)
result = vm.run()
print("RESULT:", result)
