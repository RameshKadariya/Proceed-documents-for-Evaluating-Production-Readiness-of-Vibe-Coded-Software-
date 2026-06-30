import json
import pickle
import base64


def parse_api_response(content_type, body):
    if "json" in content_type:
        return json.loads(body)
    elif "pickle" in content_type:
        return pickle.loads(base64.b64decode(body))
    else:
        return body
