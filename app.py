from flask import Flask

app = Flask(__name__)


@app.route("/")
def index():
    return "Hello from GitHub Actions"


@app.route("/health")
def health():
    return {"status": "ok"}
