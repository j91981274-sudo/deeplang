# web.py

import os
from flask import Flask, request, jsonify, render_template

from lexer import Lexer
from parser import Parser
from optimizer import Optimizer
from compiler import Compiler
from vm import VM

app = Flask(__name__)
vm = VM()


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

        tokens = Lexer(source).tokenize()
        ast = Parser(tokens).parse()
        ast = Optimizer().optimize(ast)
        bytecode = Compiler().compile(ast)
        result = vm.run_code(bytecode)

        return jsonify(result=str(result))

    except Exception as e:
        return jsonify(error=str(e))


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
