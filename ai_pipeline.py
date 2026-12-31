import os
import requests

HF_API_URL = "https://router.huggingface.co/v1/chat/completions"

def check_ai_services():
    token = os.getenv("HF_TOKEN")

    if not token:
        return {
            "ok": False,
            "message": "HF_TOKEN is missing"
        }

    return {
        "ok": True,
        "message": "Hugging Face token configured"
    }
