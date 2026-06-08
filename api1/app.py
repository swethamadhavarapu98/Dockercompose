from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/api1')
def api1():
    return jsonify({
        "message": "Hello from API 1"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)