
from flask import Flask, jsonify

# Create the Flask application
app = Flask(__name__)

# Store notes in memory
notes = [
    {"id": 1, "content": "Learn Git basics"},
    {"id": 2, "content": "Build my first Docker container"},
    {"id": 3, "content": "Complete SkillMe Week 1 assignment"}
]


# Home route
@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to DevDeploy Notes API!",
        "project": "SkillMe Week 1 DevOps Internship"
    })


# Notes route
@app.route("/notes")
def get_notes():
    return jsonify(notes)


# Health check route
@app.route("/health")
def health():
    return jsonify({"status": "ok"})


# Start the application
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)

