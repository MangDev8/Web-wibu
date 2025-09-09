from flask import Flask, render_template
import os

app = Flask(__name__)

BASE_DIR = "/storage/emulated/0/Documents/SPCKProjects"

@app.route("/")
def index():
    projects = os.listdir(BASE_DIR)
    return render_template("index.html", projects=projects)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)