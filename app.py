from flask import Flask
app = Flask(__name__)

@app.route("/")
def hello():
    return "python-in-30min"

if __name__ == "__main__":
    app.run()