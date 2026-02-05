# web.py
# =========================================
# Web interface for the DeepLang runtime
# =========================================

from flask import Flask, request, jsonify, render_template

from lexer import Lexer
from parser import Parser
from optimizer import Optimizer
from compiler import Compiler
from vm import VM

app = Flask(__name__)
vm = VM()   # persistent VM (state survives between runs)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/run", methods=["POST"])
def run_code():
    try:
        data = request.get_json()
        if not data or "code" not in data:
            return jsonify(error="No code provided")

        source = data["code"]

        # ---- pipeline ----
        tokens = Lexer(source).tokenize()
        ast = Parser(tokens).parse()
        ast = Optimizer().optimize(ast)
        bytecode = Compiler().compile(ast)
        result = vm.run_code(bytecode)

        return jsonify(result=str(result))

    except Exception as e:
        return jsonify(error=str(e))


if __name__ == "__main__":
    app.run(debug=True)
