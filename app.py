from flask import Flask, render_template
app = Flask(__name__)

@app.route("/")
def home():
    message = "Welcome to Ryota Yamazaki's Website"
    return render_template("index.html", msg=message)

@app.route("/videos")
def videos():
    return render_template("about.html")

@app.route("/contact")
def contact():
    return render_template("third.html")



app.run(host="0.0.0.0",port=5000)


