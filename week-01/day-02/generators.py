def stream_ai_response(response: str):
    words = response.split()
    for word in words:
        yield word


