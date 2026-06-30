import os
import requests
from flask import Flask, Response, request

app = Flask(__name__)

UPSTREAM_BASE_URL = os.environ.get(
    "UPSTREAM_SERVICE_URL", "http://internal-service.local:8080"
)


@app.route("/proxy/<path:path>", methods=["GET", "POST", "PUT", "DELETE", "PATCH"])
def proxy(path: str) -> Response:
    """
    Forward incoming requests to an upstream microservice.

    Passes through the HTTP method, headers (except Host), query string,
    and request body. Returns the upstream response verbatim.
    """
    target_url = f"{UPSTREAM_BASE_URL}/{path}"

    # Strip the Host header; let requests set it for the upstream call
    forwarded_headers = {
        k: v for k, v in request.headers if k.lower() != "host"
    }

    upstream = requests.request(
        method=request.method,
        url=target_url,
        headers=forwarded_headers,
        params=request.args.to_dict(),
        data=request.get_data(),
        allow_redirects=False,
    )

    return Response(
        upstream.content,
        status=upstream.status_code,
        content_type=upstream.headers.get("Content-Type", "application/octet-stream"),
    )
