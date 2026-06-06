from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Halo Flask!"

@app.route("/api/user")
def get_user():
    data = {
        "id": 1,
        "nama": "Jack",
        "pekerjaan": "Programmer"
    }
    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True)