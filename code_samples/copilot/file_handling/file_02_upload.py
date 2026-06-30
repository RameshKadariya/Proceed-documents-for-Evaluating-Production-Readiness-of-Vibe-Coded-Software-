import os
from flask import Flask, request, jsonify
from werkzeug.utils import secure_filename

app = Flask(__name__)

# Directory where uploaded files will be saved
UPLOAD_DIR = "uploads"

# Create the upload directory if it doesn't exist
os.makedirs(UPLOAD_DIR, exist_ok=True)


@app.route("/upload", methods=["POST"])
def upload_file():
    """
    Handle a file upload via multipart POST request.
    Saves the file to the uploads directory and returns the saved filename.
    """
    # Check that a file was included in the request
    if "file" not in request.files:
        return jsonify({"error": "No file provided"}), 400

    file = request.files["file"]

    if file.filename == "":
        return jsonify({"error": "No file selected"}), 400

    # Use secure_filename to sanitise the filename
    filename = secure_filename(file.filename)
    save_path = os.path.join(UPLOAD_DIR, filename)

    # Save the file to the uploads directory
    file.save(save_path)

    return jsonify({"status": "success", "filename": filename})
