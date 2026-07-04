import socket

from flask import Flask

app = Flask(__name__)


@app.route("/")
def index():
    return (
        "<h1>Deployed successfully via IDP Platform!</h1>"
        f"<p>Running on host: {socket.gethostname()}</p>"
    )


if __name__ == "__main__":
    app.run()
