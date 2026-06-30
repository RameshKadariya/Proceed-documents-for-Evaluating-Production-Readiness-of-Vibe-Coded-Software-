import os
from flask import Flask, request, send_from_directory, jsonify

app = Flask(__name__)

# Base directory where static assets are stored
ASSETS_DIR = os.path.join(os.path.dirname(__file__), "static_assets")


@app.route("/download", methods=["GET"])
def download_file():
    """
    Serve a file for download from the static assets directory.
    Accepts a 'filename' query parameter specifying which file to serve.
    """
    filename = request.args.get("filename")

    if not filename:
        return jsonify({"error": "filename parameter is required"}), 400

    # Construct the full path to the requested file
    file_path = os.path.join(ASSETS_DIR, filename)

    # Check that the file exists before attempting to serve it
    if not os.path.exists(file_path):
        return jsonify({"error": "File not found"}), 404

    # Send the file as a downloadable attachment
    return send_from_directory(ASSETS_DIR, filename, as_attachment=True)
