from flask import Flask, render_template, request
from calculator import calculate

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""

    if request.method == "POST":
        num1 = float(request.form["num1"])
        num2 = float(request.form["num2"])
        operation = request.form["operation"]

        result = calculate(num1, num2, operation)

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
