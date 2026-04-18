from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return jsonify({"message": "Flask Backend Running"})

@app.route("/report", methods=["POST"])
def report():
    data = request.json
    return jsonify({
        "status": "Report received",
        "data": data
    })

if __name__ == "__main__":
    app.run(debug=True, port=5000)