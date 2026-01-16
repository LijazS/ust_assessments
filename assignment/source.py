from fastapi import FastAPI,Request, Form
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
import sqlite3

app= FastAPI()
templates = Jinja2Templates(directory="templates")

db = "senroll.db"

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("sindex.html", {"request": request})

# @app.route("/add")
# def add():
#     return render_template("sadd.html")
# @app.route("/savedetails",methods = ["POST","GET"])
# def savedeatils():
#     msg = "msg"
#     if request.method == "POST":
#         try:
#             name = request.form["name"]
#             email = request.form["email"]
#             address = request.form["address"]
#             number = request.form["number"]
#             college_name = request.form["college_name"]
#             city = request.form["city"]
#             state = request.form["state"]
#             with sqlite3.connect("senroll.db") as con:
#                 cur = con.cursor()
#                 cur.execute("INSERT into ens (name,email,address,number,college_name,city,state) values (?,?,?,?,?,?,?)",(name,email,address,number,college_name,city,state))
#                 con.commit()
#                 msg = "Your Details have been Successfully Submitted"
#         except:
#             con.rollback()
#             msg = "Sorry! Please fill all the details in the form"
#         finally:
#             return render_template("ssuccess.html",msg = msg)
#             con.close()
            
# @app.route("/view")
# def view():
#     con = sqlite3.connect("senroll.db")
#     con.row_factory = sqlite3.Row
#     cur = con.cursor()
#     cur.execute("select * from ens")
#     rows = cur.fetchall()
#     return render_template("sview.html",rows = rows)
    
# @app.route("/data")
# def data_response():
#     con = sqlite3.connect("senroll.db")
#     cur = con.cursor()
#     cur.execute("select * from ens")
#     rows = cur.fetchall()
#     js = jsonify({'students':rows})
#     return js
    
# if __name__ == "__main__":
#     app.run(debug = True,port=1234)

@app.get("/add", response_class=HTMLResponse)
def add(request: Request):
    return templates.TemplateResponse("sadd.html", {"request": request})

@app.post("/savedetails", response_class=HTMLResponse)
def save_details(
    request: Request,
    name: str = Form(),
    email: str = Form(),
    address: str = Form(),
    number: str = Form(),
    college_name: str = Form(),
    city: str = Form(),
    state: str = Form()
):
    msg = ""
    try:
        with sqlite3.connect("senroll.db") as con:
            cur = con.cursor()
            cur.execute(
                "INSERT INTO ens (name,email,address,number,college_name,city,state) VALUES (?,?,?,?,?,?,?)",
                (name, email, address, number, college_name, city, state)
            )
            con.commit()
            msg = "Your Details have been Successfully Submitted"
    except Exception:
        msg = "Sorry! Please fill all the details in the form"

    return templates.TemplateResponse("ssuccess.html", {"request": request, "msg": msg})


@app.get("/view", response_class=HTMLResponse)
def view(request: Request):
    con = sqlite3.connect("senroll.db")
    con.row_factory = sqlite3.Row
    cur = con.cursor()
    cur.execute("SELECT * FROM ens")
    rows = cur.fetchall()
    return templates.TemplateResponse("sview.html", {"request": request, "rows": rows})

@app.get("/data")
def data():
    con = sqlite3.connect("senroll.db")
    con.row_factory = sqlite3.Row
    cur = con.cursor()
    cur.execute("SELECT * FROM ens")
    rows = cur.fetchall()
    return JSONResponse({"students": [dict(row) for row in rows]})