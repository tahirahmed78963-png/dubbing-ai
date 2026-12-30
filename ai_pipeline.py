import os
import requests

def check_ai_services():
    token = os.getenv("HF_TOKEN")

    if not token:
        return {
            "ok": False,
            "message": "Hugging Face token is not configured"
        }

    return {
        "ok": True,
        "message": "AI service token is configured"
    }
