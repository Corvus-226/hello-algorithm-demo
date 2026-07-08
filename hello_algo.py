def say_hello(name: str = "Academia", times: int = 1) -> dict:
    times = max(1, min(int(times), 5))
    messages = [f"Hello, {name}!" for _ in range(times)]
    message = " ".join(messages)

    return {
        "message": message,
        "length": len(message),
        "times": times,
    }
