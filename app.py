"""
from flask import Flask,request

app = Flask(__name__)

@app.route("/search")
def home():
    name=request.args.get("name","guest")
    return f"hello welcome searched by name :{name}"

"""
"""
from flask import Flask,redirect

app  = Flask(__name__)

@app.route("/")
def home():
    return redirect("/about")
@app.route("/about")
def about():
    return "welcome to this page"
app.run(debug=True,use_reloader=False)
"""
"""
from flask import Flask,redirect,url_for
app = Flask(__name__)

@app.route("/")
def home():
    return redirect(url_for("about"))
@app.route("/about")
def about():
    return "this is your redirect page"

app.run(debug=True,use_reloader=False)
"""
"""
from flask import Flask,render_template

app = Flask(__name__)
@app.route("/")
def base():
    return render_template("base.html")
@app.route("/about")
def home():
    name = "rajesh"
    age = 19
    return render_template("index.html", name=name,age = age)
app.run(debug=True,use_reloader=False)
"""
"""
import mysql.connector
from flask import Flask,request,render_template

app = Flask(__name__)

@app.route("/")
def home():
    return "flask is running now type add on search bar"

def get_connection():
    return mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "123456789",
        database = "flask_db"
        )
@app.route("/add", methods = ["GET","POST"])
def add():
    if request.method == "POST":
        name = request.form["name"]
        age =  request.form["age"]
        
        conn = get_connection()
        cur = conn.cursor()
        
        cur.execute(
            "insert into student (name,age) values (%s,%s)",(name,age)
            )
        conn.commit()
        conn.close()
        
        return "student added sucessfully"
    return render_template("add.html")
@app.route("/students")
def students():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("select * from student")
    data = cur.fetchall()
    conn.close()
    return str(data)

app.run(debug=True,use_reloader=False)
"""
"""
import mysql.connector
from flask import Flask,render_template,request

app = Flask(__name__)
@app.route("/")
def home():
    return render_template("home.html")
def get_connect():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password = "123456789",
        database="flask_db"
        )
@app.route("/add",methods=["GET","POST"])
def add():
    if request.method == "POST":
        name = request.form["name"]
        age = request.form["age"]
        
        conn = get_connect()
        cur = conn.cursor()
        
        cur.execute(
            "insert into student (name,age) values(%s,%s)",(name,age)
            
            )
        conn.commit()
        conn.close()
        return "student added sucessfully"
    return render_template("add.html")
@app.route("/students")
def students():
    conn = get_connect()
    cur = conn.cursor()
    cur.execute(
        "select * from student"
        )
    data = cur.fetchall()
    conn.close()
    return str(data)

@app.route("/update",methods=["GET","POST"])
def update():
    print("update is called")
    if request.method == "POST":
        print("post is recieved")
        s_id = request.form["id"]
        name = request.form["name"]
        age = request.form["age"]
        print(s_id,name,age)
        
        conn = get_connect()
        cur = conn.cursor()
        try:
            cur.execute(
            
            (name,age,s_id)
            )
            print("rows_updated :",cur.rowcount)
            conn.commit()
        except Exception as e:
            print("ERROR",e)
        finally:
            conn.close()
        
        return "student update sucessfully and update is working "
    return render_template("update.html")

@app.route("/delete",methods=["GET","POST"])
def delete():
    if request.method == "POST":
        s_id = request.form["id"]
        
        conn = get_connect()
        cur = conn.cursor()
        cur.execute(
            
            (s_id,)
            
            )
        conn.commit()
        conn.close()
        
        return "student is deleted sucessfully"
    return render_template("delete.html")

        
app.run(debug=True,use_reloader=False)
"""
from flask import Flask, render_template, request
from database import get_connect

app = Flask(__name__)


# ---------------- HOME ----------------
@app.route("/")
def home():
    return render_template("home.html")


# ---------------- ADD STUDENT ----------------
@app.route("/add", methods=["GET", "POST"])
def add():

    if request.method == "POST":

        name = request.form["name"]
        age = request.form["age"]

        conn = get_connect()
        cur = conn.cursor()

        cur.execute(
            "INSERT INTO student(name, age) VALUES(%s, %s)",
            (name, age)
        )

        conn.commit()
        conn.close()

        return "Student Added Successfully"

    return render_template("add.html")


# ---------------- VIEW STUDENTS ----------------
@app.route("/students")
def students():

    conn = get_connect()
    cur = conn.cursor()

    cur.execute("SELECT * FROM student")

    data = cur.fetchall()

    conn.close()

    return render_template("students.html", students=data)


# ---------------- UPDATE STUDENT ----------------
@app.route("/update", methods=["GET", "POST"])
def update():

    if request.method == "POST":

        s_id = request.form["id"]
        name = request.form["name"]
        age = request.form["age"]

        conn = get_connect()
        cur = conn.cursor()

        try:

            cur.execute(
                """
                UPDATE student
                SET name=%s,
                    age=%s
                WHERE id=%s
                """,
                (name, age, s_id)
            )

            conn.commit()

            if cur.rowcount > 0:
                message = "Student Updated Successfully"
            else:
                message = "Student ID Not Found"

        except Exception as e:

            message = f"Error : {e}"

        finally:

            conn.close()

        return message

    return render_template("update.html")


# ---------------- DELETE STUDENT ----------------
@app.route("/delete", methods=["GET", "POST"])
def delete():

    if request.method == "POST":

        s_id = request.form["id"]

        conn = get_connect()
        cur = conn.cursor()

        try:

            cur.execute(
                "DELETE FROM student WHERE id=%s",
                (s_id,)
            )

            conn.commit()

            if cur.rowcount > 0:
                message = "Student Deleted Successfully"
            else:
                message = "Student ID Not Found"

        except Exception as e:

            message = f"Error : {e}"

        finally:

            conn.close()

        return message

    return render_template("delete.html")


# ---------------- RUN APP ----------------
if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)
    
        
        