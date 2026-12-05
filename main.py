from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def main():
    return render_template("index.html")


@app.route("/add")
def add():
    return render_template("addphoto.html")


@app.route("/addphoto", methods=["POST"])
def addphoto():
    photo = request.files.get("photo")
    print(photo.filename)
    return "OK"


if __name__ == "__main__":
    app.run(debug=True)