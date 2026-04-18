from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Hello from Python</h1><p>Your private platform now supports Flask.</p>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=4000)
