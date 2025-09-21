from flask import Flask, render_template,request
import sqlite3

def get_connection():
    global conn
    conn = sqlite3.connect("dog_tables.db")


app = Flask(__name__)
@app.route("/")
def webpage():
    return render_template("index.html")

@app.route("/information/")
def dog_info():
    return render_template("dog_forms.html")

@app.route("/administrator/",methods=['GET','POST'])
def welcome_admin():
    username = request.form['username']
    password = int(request.form['pass'])
    get_connection()
    row = conn.execute(f"select * from admin_login where username = ? and password = ?",(username,password,)).fetchone()
    if username is not None and password is not None:
        if username == row[0] and password == row[1]:
            return render_template("Welcome Admin.html")
        elif username != row[0] or password != row[1]:
            return render_template("index.html")

if __name__=="__main__" :
    app.run(debug=True,port=8000)



