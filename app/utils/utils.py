def make_response(code, status: str, message: str, data = {}, error: bool = False):
    response = {
        "status" : status,
        "message" : message,
    }

    if(error):
        response["error"] = data
    else:
        response["data"] = data

    return response, code
