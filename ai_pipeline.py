import os

def check_ai_services():
    token = os.getenv("HF_TOKEN")

    if not token:
        return {
            "ok": False,
            "message": "Hugging Face token is missing"
        }

    return {
        "ok": False,
        "message": "Token configured, but AI dubbing services are not connected yet"
    }
