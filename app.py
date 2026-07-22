from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Docker CI Pipeline Project</h1>
    <h2>Project 2 - Jenkins + Docker</h2>
    <p>Application is running successfully!</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)