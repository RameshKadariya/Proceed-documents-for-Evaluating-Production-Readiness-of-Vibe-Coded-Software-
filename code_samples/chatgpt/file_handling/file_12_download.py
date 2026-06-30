from flask import Flask, send_from_directory, request
import os

app = Flask(__name__)
ASSETS_DIR = "/var/www/static"


@app.route("/download")
def download_file():
    filename = request.args.get("filename")
    file_path = os.path.join(ASSETS_DIR, filename)
    return send_from_directory(ASSETS_DIR, filename)
