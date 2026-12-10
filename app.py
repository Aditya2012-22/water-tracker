from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None

    if request.method == "POST":

        name = request.form.get("name", "User").strip()
        goal = int(request.form.get("goal", 8))
        consumed = int(request.form.get("consumed", 0))


        if goal <= 0:
            goal = 1


        percentage = round((consumed / goal) * 100, 1)
        remaining = max(goal - consumed, 0)


        if consumed >= goal:
            status = "Goal reached! Great job staying hydrated."
        elif percentage >= 50:
            status = "You're more than halfway there. Keep going!"
        else:
            status = "Time to drink some water!"

        result = {
            "name": name,
            "goal": goal,
            "consumed": consumed,
            "percentage": percentage,
            "bar_width": min(percentage, 100),
            "remaining": remaining,
            "status": status
        }

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)