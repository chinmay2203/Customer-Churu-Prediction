# app.py
from flask import Flask, render_template, request
from model import regressor_model

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def customer_chrun_view():
    if request.method == 'GET':
        return render_template("form.html")
    elif request.method == 'POST':
        gender = float(request.form["gender"])
        age = float(request.form["age"])
        tenure = float(request.form["tenure"])
        monthlyCharges = float(request.form["monthlyCharges"])
        totalCharges = float(request.form["totalCharges"])
        paymentMethod = float(request.form["paymentMethod"])
        contractType = float(request.form["contractType"])
        internetService = float(request.form["internetService"])
        streamingServices = float(request.form["streamingServices"])
        techSupport = float(request.form["techSupport"])
        op_array = regressor_model.predict([[gender, age, tenure,monthlyCharges,totalCharges, paymentMethod, contractType,internetService,streamingServices,techSupport]])
        y_pred = round(op_array[0], 2)
        return render_template("output.html", predicted_churn_analysis=y_pred)

if __name__ == '__main__':
    app.run(debug=True)