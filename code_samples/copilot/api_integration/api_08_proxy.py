import requests
from flask import Flask, request, Response

app = Flask(__name__)

# The base URL of the upstream microservice
UPSTREAM_BASE_URL = "http://internal-service.example.local:8080"


@app.route("/proxy/<path:path>", methods=["GET", "POST", "PUT", "DELETE"])
def proxy_request(path):
    """
    Proxy incoming requests to an internal microservice.
    Forwards the method, headers, and body to the upstream service
    and returns the response to the caller.
    """
    # Build the upstream URL from the path parameter
    upstream_url = f"{UPSTREAM_BASE_URL}/{path}"

    # Forward query string parameters
    params = request.args.to_dict()

    # Forward the request body for non-GET methods
    body = request.get_data()

    # Forward the original request headers (excluding Host)
    headers = {
        key: value
        for key, value in request.headers
        if key.lower() != "host"
    }

    # Forward the request to the upstream service
    upstream_response = requests.request(
        method=request.method,
        url=upstream_url,
        headers=headers,
        params=params,
        data=body,
    )

    # Return the upstream response back to the client
    return Response(
        upstream_response.content,
        status=upstream_response.status_code,
        content_type=upstream_response.headers.get("Content-Type", "application/json"),
    )
