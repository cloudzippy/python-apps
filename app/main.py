from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)

@app.get("/healthz")
def healthz():
    return jsonify(status="ok")

@app.get("/greet")
def greet():
    name = request.args.get("name", "world")
    return jsonify(message=f"Hello, {name}!")

@app.post("/math/sum")
def math_sum():
    data = request.get_json(silent=True) or {}
    values = data.get("values", [])
    if not isinstance(values, list) or not all(isinstance(x, (int, float)) for x in values):
        return jsonify(error="Body must be JSON with 'values': [number, ...]"), 400
    return jsonify(count=len(values), sum=sum(values), timestamp=datetime.utcnow().isoformat() + "Z")

if __name__ == "__main__":
    # Local dev only (prod uses gunicorn in Dockerfile)
    app.run(host="0.0.0.0", port=8080, debug=True)
