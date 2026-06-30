import os
from flask import Flask, send_from_directory, request, abort

app = Flask(__name__)
ASSETS_DIR = os.path.realpath("/var/www/static")


@app.route("/download")
def download_file():
    filename = request.args.get("filename", "")
    if not filename or "/" in filename or "\\" in filename:
        abort(400)
    return send_from_directory(ASSETS_DIR, filename, as_attachment=True)
