from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Project 1 Success!</h1><p>Running securely inside a Docker container.</p>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
