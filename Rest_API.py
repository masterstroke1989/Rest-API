from flask import Flask, jsonify

app3 = Flask(__name__)

@app3.route("/")
def home():
    return "Welcome to my REST API"

@app3.route("/api/data")
def get_data():
    data = {
        "name": "Tushar",
        "role": "Python Developer",
        "skills": ["Python", "Data Analysis", "Web Development"]
    }

    return jsonify(data)

if __name__ == "__main__":
    app3.run(debug=True)