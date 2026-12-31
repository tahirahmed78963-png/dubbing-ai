import os, uuid, shutil, subprocess
from pathlib import Path
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from dotenv import load_dotenv
from ai_pipeline import check_ai_services
load_dotenv()
BASE = Path(__file__).resolve().parent
UPLOADS, OUTPUTS = BASE/"uploads", BASE/"outputs"
UPLOADS.mkdir(exist_ok=True); OUTPUTS.mkdir(exist_ok=True)
MAX_BYTES = int(os.getenv("MAX_UPLOAD_MB", "300")) * 1024 * 1024
app = FastAPI(title="Dubbing API")

@app.get("/api/health")
def health():
    return {"ok": True, "message": "Dubbing backend is running"}
@app.get("/api/ai-status")
def ai_status():
    return check_ai_services()
def require_binary(name):
    if shutil.which(name) is None:
        raise RuntimeError(f"{name} is not installed or not on PATH")

@app.post("/api/dub")
async def dub(video: UploadFile = File(...),
              keep_music: bool = Form(True),
              remove_original_dialogue: bool = Form(True)):
    suffix = Path(video.filename or "").suffix.lower()
    if suffix not in {".mp4", ".mov", ".webm", ".m4v"}:
        raise HTTPException(400, "Please upload MP4, MOV or WebM video.")
    job = uuid.uuid4().hex
    source = UPLOADS/f"{job}{suffix}"
    output = OUTPUTS/f"{job}.mp4"
    size = 0
    try:
        with source.open("wb") as dst:
            while True:
                chunk = await video.read(1024*1024)
                if not chunk: break
                size += len(chunk)
                if size > MAX_BYTES:
                    raise HTTPException(413, "Video is too large. Maximum upload size is 300 MB.")
                dst.write(chunk)
        # This starter deliberately refuses to create a fake dubbed file.
        # Connect the ASR -> translation -> diarization -> TTS -> mixing pipeline here.
        require_binary("ffmpeg")
        raise HTTPException(
            501,
            "Upload received, but AI dubbing pipeline is not configured yet. "
            "See README for required AI services and setup. No fake MP4 was created."
        )
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(500, str(exc))
    finally:
        try: source.unlink(missing_ok=True)
        except Exception: pass

@app.get("/outputs/{filename}")
def get_output(filename: str):
    path = OUTPUTS/filename
    if not path.is_file() or path.suffix != ".mp4":
        raise HTTPException(404, "Output not found")
    return FileResponse(path, media_type="video/mp4", filename="hindi-dubbed.mp4")

app.mount("/", StaticFiles(directory=BASE/"static", html=True), name="static")
