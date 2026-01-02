import pandas as pd
import os
from cs50 import SQL
import sqlite3
from flask import Flask, render_template, redirect, request, session
from assistant import login_required, apology
from werkzeug.security import check_password_hash, generate_password_hash
from flask_session import Session

# configuring Flask
app = Flask(__name__)
if __name__ == "__main__":
    app.run(debug=True)

# configuring Session
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

db = SQL("sqlite:///estimate.db")


@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response


# the print statements are for checking purposes
df = pd.read_csv("lung_cancer_dataset.csv")
print(df)
# dropping unnecessary columns
new_df = df.drop(columns=['copd_diagnosis', 'alcohol_consumption', 'patient_id', 'gender'])
#replacing key words with values in table for clarity sake
new_new = new_df.replace({"Yes": 1,  "No": 0, "High": 1, "Low": 0, "Medium": 0.5})
print(new_new)
pd.set_option('future.no_silent_downcasting', True)

lung_cancer_correlation = new_new.corrwith(new_new["lung_cancer"])
# weights are the results of the correlations for each metric with lung cancer
weight = {}
weight["age"] = lung_cancer_correlation[0]
weight["pack_years"] = lung_cancer_correlation[1]
weight["radon_exposure"] = lung_cancer_correlation[2]
weight["asbestos_exposure"] = lung_cancer_correlation[3]
weight["secondhand_smoke_exposure"] = lung_cancer_correlation[4]
weight["family_history"] = lung_cancer_correlation[5]
print(weight)
score = sum(weight. values())
print(score)

print(lung_cancer_correlation)
print("Pack years, age: " + str(new_df[["pack_years", "age"]].max()))


@app.route("/results", methods=["GET", "POST"])
def results():
    result_page = True
    # In your Flask route, real_result is a specific value (like "Low", "Medium", or "High") that you want to display. In your HTML template, you should use {{ real_result }} to display this value.

# The {{ real_result.results }} syntax would be used if real_result were an object with an attribute called results, but in this case, real_result is just a string.

    get_result = db.execute(
        "SELECT Age, pack_years, radon_exposure, asbestos_exposure, secondhand_smoking, family_history, patient_id , (Age+ pack_years+ radon_exposure+ asbestos_exposure+ secondhand_smoking+ family_history) as RESULT FROM health_info WHERE patient_id =?", session["user_id"])
# using quartiles
    print("ghdjenjk------------------")
    print(get_result[-1]["RESULT"])
    if get_result[-1]["RESULT"] <= 0.25 * score:
        db.execute("INSERT into results(results_id, results) VALUES(?,?)",
                   session["user_id"], "Low")
    elif get_result[-1]["RESULT"] < 0.75 * score and get_result[-1]["RESULT"] > 0.25 * score:
        db.execute("INSERT into results(results_id, results) VALUES(?,?)",
                   session["user_id"], "Medium")
    else:
        db.execute("INSERT into results(results_id, results) VALUES(?,?)",
                   session["user_id"], "High")
    result = db.execute("SELECT * FROM results WHERE results_id = ?", session["user_id"])
    real_result = result[-1]["results"]
    print(real_result)
    return render_template("results.html", result=result, result_page=result_page, real_result=real_result)


@app.route("/giving", methods=["GET", "POST"])
@login_required
def giving():

    return render_template("giving.html")


@app.route("/estimate", methods=["GET", "POST"])
@login_required
def questions():
    estimate_page = True
    if request.method == "POST":

        # calculation to get age score which is age/max age from pandas data frame
        age_calculation = int(request.form.get("age"))/int(new_df["age"].max())

        # 12 *20=240 pack_years = number of cigarettes/20 * number of years smoked. To get number of years from months just divide by 20
        pack_years_calculation = float(request.form.get(
            "cigarette_number")) * float(request.form.get("cigarette_months"))/(240.00 * new_df["pack_years"].max())
        radon_exposure = request.form.get("radon_exposure")
        family = request.form.get("family_history")
        asbestos_exposure = request.form.get("asbestos_exposure")
        second_hand_smoking = request.form.get("secondhand_smoking")

        print("destiny ===================================================")
        print(radon_exposure)

        # replacing the metrics with values for calculation purposes
        # since exposure is unique with the values
        # creating a condition to change the values of radon_exposure into numbers
        if radon_exposure == "Medium":
            radon_exposure = 0.5
            print('We did it!')
        elif radon_exposure == "High":
            radon_exposure = 1
        elif radon_exposure == "Low" or radon_exposure == "Unsure":
            radon_exposure = 0

        def replacements(metrics):
            if metrics == "Yes":
                return 1
            else:
                return 0

        input_results = db.execute("INSERT INTO health_info(Age, pack_years, radon_exposure, asbestos_exposure, secondhand_smoking, family_history, patient_id) VALUES(?,?,?,?,?,?,?) ", age_calculation * weight["age"],
                                   pack_years_calculation * weight["pack_years"], radon_exposure * weight["radon_exposure"], replacements(
                                       asbestos_exposure) * weight["asbestos_exposure"], replacements(second_hand_smoking) * weight["secondhand_smoke_exposure"],
                                   replacements(family) * weight["family_history"],
                                   session["user_id"])

        history = db.execute(
            "INSERT INTO history( time, history_id) VALUES( CURRENT_TIMESTAMP, ?)", session["user_id"])

        # the weights are the correlations

        return redirect("/results")

    return render_template("questions.html", estimate_page=estimate_page)


# use of logic from register route cs50 finance
@app.route("/login", methods=["GET", "POST"])
def login():
    session.clear()
    if request.method == "POST":
        if not request.form.get("username"):
            return apology("must provide username", 403)

        # Ensure password was submitted
        elif not request.form.get("password"):
            return apology("must provide password", 403)

        # Query database for username
        user_info = db.execute(
            "SELECT * FROM users WHERE username = ?", request.form.get("username")
        )

        # Ensure username exists and password is correct
        if len(user_info) != 1 or not check_password_hash(
            user_info[0]["password"], request.form.get("password")
        ):
            return apology("invalid username and/or password", 403)

        # Remember which user has logged in
        session["user_id"] = user_info[0]["id"]

        # Redirect user to home page
        return redirect("/")

    return render_template("login.html")


# use of logic from register route cs50 finance
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        if not request.form.get("username"):
            print("dog")
            return apology("must provide username", 400)
        elif not request.form.get("password"):
            print("happy")
            return apology("ERROR. INSERT PASSWORD PLEASE, 400")

        elif request.form.get("password") != request.form.get("confirmpassword"):
            print("dog")
            return apology("passwords must match")

        user_info = db.execute("SELECT * FROM users WHERE username= ? ",
                               request.form.get("username"))
        print("goat")
        if len(user_info) != 0:
            if request.form.get("username") == user_info[0]["username"]:
                print("tap")
                return apology("Username already exists")

        else:
            print("utilise")
            print(request.form.get("username"))
            print(generate_password_hash(request.form.get("password")))
            insert_passwords = db.execute("INSERT INTO users (username, password) VALUES (?,?)", request.form.get(
                "username"),  generate_password_hash(request.form.get("password")))
            print(insert_passwords)
            print("factor")
            session["user_id"] = insert_passwords
     # tried to compare cs50 version to my own
# made a serious mistake with indentation the else statement was for if request.method.get=="POST"
         # rather than for if len(user_info!=0). after serious analysis and multiple print statement. used cs50ai as a guide
    # even forgot to put methods for login
            return redirect("/")
    else:
        return render_template("register.html")


@app.route("/insights", methods=["GET", "POST"])
@login_required
def insights():
    # doing this because i can't directly use the if conditional in jinja for files so i need to create a variable
    # that is always true when the route is accessed.
    insights_page = True
    return render_template("insights.html", insights_page=insights_page)

# displaying history 
@app.route("/", methods=["GET", "POST"])
@login_required
def index():
    history_page = True

    histories = db.execute(
        "SELECT DISTINCT history.time, results.results FROM history INNER JOIN results WHERE history. history_id = results.results_id AND history.history_id = ?", session["user_id"])
    return render_template("index.html",  history_page=history_page, histories=histories)


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")
