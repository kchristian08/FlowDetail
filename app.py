
from flask import Flask

app = Flask(__name__)


@app.route("/")
def index():
    return "Bem-vindo ao FlowDetail - Beta 1.0!"


if __name__ == "__main__":
    app.run()
