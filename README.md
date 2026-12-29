# Dubbing — backend starter

This package keeps the same Dubbing screen and adds a FastAPI upload endpoint.
**Important:** it is not yet a completed AI dubbing service. The endpoint currently
accepts an upload, checks FFmpeg, and returns HTTP 501 rather than pretending a
dubbed video was generated.

## Run locally

1. Install Python 3.10+ and FFmpeg.
2. Open a terminal in this folder.
3. Create a virtual environment and install dependencies:

   ```bash
   python -m venv .venv
   # Windows: .venv\Scripts\activate
   # macOS/Linux: source .venv/bin/activate
   pip install -r requirements.txt
   ```
4. Start the server:

   ```bash
   uvicorn main:app --host 127.0.0.1 --port 8000
   ```
5. Open http://127.0.0.1:8000

## What is still required for real dubbing

A real pipeline must implement these stages:
1. Chinese speech recognition with word/segment timestamps (e.g. Whisper).
2. Speaker diarization (e.g. pyannote). This identifies speakers, not their gender.
3. Optional voice-gender estimation. This is uncertain; users should be able to correct it.
4. Chinese-to-Hindi translation.
5. Hindi male/female TTS using licensed voices.
6. Speech/music separation, then mix Hindi dialogue with retained music/effects.
7. Timing adjustment and FFmpeg MP4 rendering.

The pipeline needs model downloads and may need API credentials (for example,
a Hugging Face token for some diarization models). Online services have quotas,
and hosting/inference can cost money. Music/dialogue separation is not perfect.
Do not upload videos you do not have permission to process.

## Current status

- UI: included.
- Video upload API: included.
- Real AI transcription/translation/speaker detection/TTS/audio separation/rendering: NOT included.
- Public hosting and Android APK: NOT included.
