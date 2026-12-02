from flask import Flask, render_template
import os

app = Flask(name)

@app.route("/")
def home():
return render_template("index.html")

if name == "main":
app.run(
host="0.0.0.0",
port=int(os.environ.get("PORT", 5000)),
debug=False
)