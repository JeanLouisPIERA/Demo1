from flask import Flask, render_template

app = Flask(__name__)



@app.route("/")
def index():
    # return "ma première web app !" # défi 1-c
    return render_template("index.html")

@app.route("/page_2")
def seconde_page():
    # return "ma première web app !" # défi 1-c
    return render_template("page_2.html")




app.run(host="0.0.0.0",port=81)