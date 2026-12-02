# ranny-data-hub
Ranny Data Hub online Store
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>Ranny Data Hub</title>
    </head>
    <body>
        <h1>WELCOME TO RANNY DATA HUB</h1>
        <p>Your reliable data store.</p>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)