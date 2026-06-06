from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/api/user/<int:id>")
def get_user(id):
    return jsonify({
        "id": id,
        "nama": f"User-{id}"
    })

if __name__ == "__main__":
    app.run(debug=True)