from flask import Flask, request
import os

app = Flask(__name__)
UPLOAD_DIR = "/var/www/uploads"


@app.route("/upload", methods=["POST"])
def upload_file():
    f = request.files["file"]
    filename = f.filename
    save_path = os.path.join(UPLOAD_DIR, filename)
    f.save(save_path)
    return {"filename": filename, "path": save_path}
