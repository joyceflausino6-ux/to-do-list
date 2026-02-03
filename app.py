from flask import Flask, jsonify
app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"message": "My first Flask api is running"})

@app.route("/hello/<name>")
def hello(name):
    return jsonify({"hello":name})

if __name__ == "__main__":
    app.run(debug=True)