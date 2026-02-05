# run_bc.py

from lexer import Lexer
from parser import Parser
from optimizer import Optimizer
from compiler import Compiler
from vm import VM

print("DeepLang REPL — persistent mode")
print("Empty line = run | Ctrl+C to exit\n")

vm = VM()   # 🔥 ONE VM FOR LIFE

while True:
    lines = []
    while True:
        try:
            l = input("... ")
        except KeyboardInterrupt:
            print("\nbye 👋")
            exit(0)

        if not l.strip():
            break
        lines.append(l)

    if not lines:
        continue

    src = "\n".join(lines)
    tokens = Lexer(src).gen()
    ast = Parser(tokens).parse()
    ast = Optimizer().optimize(ast)

    code = Compiler().compile(ast)
    result = vm.run_code(code)
    print("=>", result)
