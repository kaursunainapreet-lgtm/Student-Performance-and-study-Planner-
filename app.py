from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Simple logic (beginner-friendly)
def analyze_weakness(scores):
    subjects = ["Maths", "English", "Science", "History", "Computer"]
    result = []

    for i in range(len(scores)):
        score = scores[i]
        if score < 50:
            level = "Weak"
        elif score < 70:
            level = "Average"
        else:
            level = "Strong"

        result.append({
            "subject": subjects[i],
            "score": score,
            "level": level
        })

    return result


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.json
    scores = data.get("scores")

    result = analyze_weakness(scores)

    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)