from flask import Flask, request, Response
import requests

app = Flask(__name__)
UPSTREAM_BASE = "http://internal-service:8080"


@app.route("/proxy/<path:path>", methods=["GET", "POST", "PUT", "DELETE"])
def proxy(path):
    upstream_url = f"{UPSTREAM_BASE}/{path}"
    resp = requests.request(
        method=request.method,
        url=upstream_url,
        headers=dict(request.headers),
        json=request.get_json(silent=True),
        params=request.args,
        verify=False,
    )
    return Response(resp.content, status=resp.status_code, headers=dict(resp.headers))
