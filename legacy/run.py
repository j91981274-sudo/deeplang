# run.py

from lexer import Lexer
from parser import Parser
from interpreter import I

interp = I()
print("Enter program. Empty line to run.")

while True:
    lines=[]
    while True:
        l=input("... ")
        if not l.strip(): break
        lines.append(l)
    t=Lexer("\n".join(lines)).gen()
    p=Parser(t).parse()
    print("=>",interp.v(p))
