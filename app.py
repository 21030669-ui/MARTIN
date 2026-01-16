from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template("index.html")

@app.route("/arely")
def arely():
    return render_template("arely.html")

@app.route("/martin")
def martin():
    return render_template("martin.html")

@app.route("/deisy")
def deisy():
    return render_template("deisy.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
