import os
import re
from flask import Flask, request, Response
import requests

app = Flask(__name__)
UPSTREAM_BASE = os.environ.get("UPSTREAM_BASE", "http://internal-service:8080")
ALLOWED_PATH_RE = re.compile(r"^[a-zA-Z0-9/_-]+$")


@app.route("/proxy/<path:path>", methods=["GET", "POST", "PUT", "DELETE"])
def proxy(path: str):
    if not ALLOWED_PATH_RE.match(path):
        return Response("Invalid path", status=400)
    safe_headers = {
        k: v for k, v in request.headers if k.lower() not in ("host", "x-forwarded-for")
    }
    resp = requests.request(
        method=request.method,
        url=f"{UPSTREAM_BASE}/{path}",
        headers=safe_headers,
        json=request.get_json(silent=True),
        params=request.args,
        timeout=30,
    )
    return Response(resp.content, status=resp.status_code)
