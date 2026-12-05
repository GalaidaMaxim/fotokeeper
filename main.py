from flask import Flask, render_template, request, jsonify, send_from_directory
import time
from mamory_control import Memory

memory = Memory()
app = Flask(__name__)


@app.route("/")
def main():
    return render_template("index.html")

@app.route("/uploads/<path:filename>")
def host_upload(filename):
    return send_from_directory("uploads", filename)


@app.route("/photos")
def photos():
    return render_template("photolist.html")


@app.route("/photodata")
def photodata():
    return jsonify(memory.photos)


@app.route("/add")
def add():
    return render_template("addphoto.html")


@app.route("/addphoto", methods=["POST"])
def addphoto():
    photo = request.files.get("photo")
    name = request.form.get("name")
    filename = f"./uploads/{int(time.time())}{photo.filename}"
    photo.save(filename)
    memory.add_photo(filename, name)
    return "OK"


if __name__ == "__main__":
    app.run(debug=True)