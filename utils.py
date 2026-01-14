import json

def response(status_code, message, data=None):
    body = {"message": message}

    if data:
        body["data"] = data

    return {
        "statusCode": status_code,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(body)
    }
