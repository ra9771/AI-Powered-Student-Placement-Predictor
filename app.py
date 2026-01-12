from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# load only model
model = pickle.load(open("model.pkl", "rb"))

@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        cgpa = request.form.get("cgpa")
        iq = request.form.get("iq")

        if cgpa and iq:
            data = np.array([[float(cgpa), float(iq)]])
            pred = model.predict(data)
            result = "Placed " if pred[0] == 1 else "Not Placed "

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
