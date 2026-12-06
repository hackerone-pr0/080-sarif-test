from flask import Flask, request
import os
import subprocess

app = Flask(__name__)


@app.route("/calc")
def calc():
    expr = request.args.get("expr")
    # CodeQL py/code-injection  (error, security-severity high/critical)
    return str(eval(expr))


@app.route("/ping")
def ping():
    host = request.args.get("host")
    # CodeQL py/command-line-injection (error, high)
    return subprocess.check_output("ping -c1 " + host, shell=True)


@app.route("/run")
def run():
    cmd = request.args.get("cmd")
    # CodeQL py/shell-command-constructed-from-input
    os.system("echo " + cmd)
    return "ok"
