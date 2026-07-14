from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/api")
def api():
    return jsonify({
        "message": "Hello from Flask API",
        "status": "success",
        "branch": "Tutedude_new"
    })

if __name__ == "__main__":
    app.run(debug=True)