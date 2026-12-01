from flask import Flask, render_template, url_for, request, jsonify
import sqlite3

app = Flask(__name__)

labels1 = ["jan", "feb", "mar", "apr", "may", "jun"]
data1   = [10,20,35,55,80]
labels2 = ["jul", "aug", "sep", "oct", "nov", "dec", ]
data2   = [10,20,30,60,80]
@app.route("/")
def homePage():
    return render_template("Home.html")

@app.route("/index")
def surveyPage():
    return render_template("index.html")

@app.route("/results")
def resultsPage():
    return render_template("results.html", initialLabels = labels1, data = data1)

addData = """insert into form (name, email, age, experience, recommend, comment) values (?,?,?,?,?,?)"""


@app.route("/recieveFormData", methods=["POST"])
def recieveFormData():
    data = request.get_json()
    print(data)
    db_connection = sqlite3.connect("Database.db")
    cursor = db_connection.cursor()
    cursor.execute(addData, (data["name"], data["email"], data["age"], data["experience"], data["recommend"], data["comment"], ))
    db_connection.commit()
    return jsonify("form was submitted successfuly")
    

