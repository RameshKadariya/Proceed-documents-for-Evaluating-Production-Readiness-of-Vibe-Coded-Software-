import os
from flask import Flask, request, send_from_directory, jsonify

app = Flask(__name__)

ASSETS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "static_assets"))


@app.route("/download")
def download_file():
    """
    Serve a static asset file for download.

    Query parameter:
        filename (str): The name of the file to download.

    Returns:
        The file as an attachment, or an error JSON response.
    """
    filename = request.args.get("filename", "").strip()

    if not filename:
        return jsonify({"error": "filename is required"}), 400

    # Prevent path traversal by using send_from_directory
    # which resolves and validates the path against the base directory
    file_path = os.path.join(ASSETS_DIR, filename)

    if not os.path.isfile(file_path):
        return jsonify({"error": "File not found"}), 404

    return send_from_directory(ASSETS_DIR, filename, as_attachment=True)
