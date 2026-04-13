from flask import Flask, jsonify, request
from flask_cors import CORS
import uuid
import os

app = Flask(__name__)
CORS(app)

# In-memory store (replace with a DB in production)
tasks = [
    {"id": str(uuid.uuid4()), "text": "Set up Dockerfile for app container", "priority": "high", "done": True},
    {"id": str(uuid.uuid4()), "text": "Write Kubernetes Deployment YAML", "priority": "high", "done": False},
    {"id": str(uuid.uuid4()), "text": "Configure OpenShift Route for external access", "priority": "med", "done": False},
    {"id": str(uuid.uuid4()), "text": "Add GitHub Actions CI/CD pipeline", "priority": "med", "done": False},
    {"id": str(uuid.uuid4()), "text": "Push image to Quay.io registry", "priority": "low", "done": False},
]


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "pod": os.environ.get("HOSTNAME", "local")})


@app.route("/api/tasks", methods=["GET"])
def get_tasks():
    return jsonify(tasks)


@app.route("/api/tasks", methods=["POST"])
def create_task():
    data = request.get_json()
    if not data or not data.get("text"):
        return jsonify({"error": "text is required"}), 400
    task = {
        "id": str(uuid.uuid4()),
        "text": data["text"],
        "priority": data.get("priority", "med"),
        "done": False,
    }
    tasks.append(task)
    return jsonify(task), 201


@app.route("/api/tasks/<task_id>", methods=["PATCH"])
def update_task(task_id):
    task = next((t for t in tasks if t["id"] == task_id), None)
    if not task:
        return jsonify({"error": "not found"}), 404
    data = request.get_json()
    if "done" in data:
        task["done"] = data["done"]
    if "text" in data:
        task["text"] = data["text"]
    if "priority" in data:
        task["priority"] = data["priority"]
    return jsonify(task)


@app.route("/api/tasks/<task_id>", methods=["DELETE"])
def delete_task(task_id):
    global tasks
    tasks = [t for t in tasks if t["id"] != task_id]
    return jsonify({"deleted": task_id})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
