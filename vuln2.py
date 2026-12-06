from flask import Flask, request
import subprocess

app = Flask(__name__)


@app.route("/lookup")
def lookup():
    name = request.args.get("name")
    # CodeQL py/command-line-injection
    return subprocess.check_output("getent hosts " + name, shell=True)
