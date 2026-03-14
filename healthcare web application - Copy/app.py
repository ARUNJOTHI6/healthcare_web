from flask import Flask, render_template, request, redirect
import pymysql

app = Flask(__name__)

# Database Connection
db = pymysql.connect(
    host="localhost",
    user="root",
    password="root",
    database="healthcare"
)

cursor = db.cursor()

# HOME PAGE
@app.route("/")
def home():
    return render_template("home.html")

# CHECKUP PAGE
@app.route("/checkups")
def checkup():
    cursor.execute("SELECT * FROM dashboard")
    
    return render_template("checkups.html")

@app.route("/add_checkup", methods=["POST"])
def add_checkup():
    
    height = request.form["height"]
    weight = request.form["weight"]
    bp = request.form["bp"]
    bg = request.form["bg"]
    bl = request.form["bl"]
    doctor = request.form["doctor"]
    water = request.form["water"]
    steps = request.form["steps"]
    date = request.form["date"]

    sql = """INSERT INTO dashboard
    (height,weight,blood_pressure,blood_group,blood_level,refered_doctor,water_level,steps_count,date)
    VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s)"""

    cursor.execute(sql,(height,weight,bp,bg,bl,doctor,water,steps,date))
    db.commit()

    return redirect("/dashboard")

# DASHBOARD PAGE
@app.route("/dashboard")
def dashboard():
    cursor.execute("SELECT * FROM dashboard")
    data = cursor.fetchall()
    return render_template("dashboard.html", data=data)


# DOCTORS LIST
@app.route("/doctors")
def doctors():

    cursor.execute("SELECT * FROM doctors")
    data = cursor.fetchall()

    return render_template("doctors.html", data=data)

@app.route("/add_doctors", methods=["POST"])
def add_doctors():

    doctor_name= request.form["doctor_name"]
    specialist= request.form["specialist"]
    phone = request.form["phone"]
    sql = """INSERT INTO doctors
    (doctor_name,specialist,phone)
    VALUES(%s,%s,%s)"""
    cursor.execute(sql,(doctor_name,specialist,phone))
    db.commit()

    return redirect("/doctors")


# MEDICAL SHOPS
@app.route("/medical")
def medical():

    cursor.execute("SELECT * FROM medical_shops")
    data = cursor.fetchall()

    return render_template("medical.html", data=data)

@app.route("/add_medicals", methods=["POST"])
def add_medicals():

    shop_name = request.form["shop_name"]
    phone = request.form["phone"]

    sql = """INSERT INTO medical_shops
    (shop_name,phone)
    VALUES(%s,%s)"""
    cursor.execute(sql,(shop_name,phone))
    db.commit()

    return redirect("/medical")


if __name__=='__main__':
    app.run(debug=True);