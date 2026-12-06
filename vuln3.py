from flask import Flask, request
import os

app = Flask(__name__)


@app.route("/archive")
def archive():
    target = request.args.get("target")
    # CodeQL py/shell-command-constructed-from-input / command-line-injection
    os.popen("tar czf /tmp/a.tgz " + target).read()
    return "ok"
