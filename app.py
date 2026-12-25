import os, uuid, shutil, subprocess, threading, time
from pathlib import Path
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel

DATA = Path(os.getenv("DATA_DIR", "/data"))
UPLOADS = DATA / "uploads"
JOBS = DATA / "jobs"
for p in (UPLOADS, JOBS): p.mkdir(parents=True, exist_ok=True)

app = FastAPI(title="M4nga Dub AI", version="0.1.0")
app.add_middleware(
    CORSMiddleware, allow_origins=["*"], allow_credentials=False,
    allow_methods=["*"], allow_headers=["*"]
)
state = {}

@app.get("/api/health")
def health():
    return {"ok": True, "name": "M4nga Dub AI", "engine": "starter-not-configured"}

@app.post("/api/jobs")
async def create_job(file: UploadFile = File(...)):
    if not file.filename.lower().endswith((".mp4", ".mov", ".mkv", ".webm")):
        raise HTTPException(400, "Please upload an MP4, MOV, MKV, or WEBM video.")
    jid = uuid.uuid4().hex[:12]
    path = UPLOADS / f"{jid}_{Path(file.filename).name}"
    size = 0
    limit = int(float(os.getenv("MAX_UPLOAD_GB", "20")) * 1024**3)
    try:
        with path.open("wb") as out:
            while chunk := await file.read(1024 * 1024):
                size += len(chunk)
                if size > limit:
                    out.close()
                    path.unlink(missing_ok=True)
                    raise HTTPException(413, "Upload exceeds server upload limit.")
                out.write(chunk)
    finally:
        await file.close()
    state[jid] = {"id": jid, "status": "uploaded", "progress": 0,
                  "message": "Upload complete. AI model adapters must be configured on the server.",
                  "filename": path.name, "size_bytes": size}
    return state[jid]

@app.get("/api/jobs/{jid}")
def get_job(jid: str):
    if jid not in state: raise HTTPException(404, "Job not found")
    return state[jid]

@app.post("/api/jobs/{jid}/start")
def start_job(jid: str):
    if jid not in state: raise HTTPException(404, "Job not found")
    # Do not claim to process when no model pipeline has been installed.
    state[jid].update(status="needs_setup", progress=0,
      message=("Upload saved. Configure the WhisperX diarization, English-to-Hindi "
               "translation, and Hindi Piper TTS worker described in README.md before starting."))
    return state[jid]

@app.get("/api/jobs/{jid}/download")
def download(jid: str):
    out = JOBS / f"{jid}_hindi.mp4"
    if not out.exists(): raise HTTPException(404, "Dubbed export is not ready.")
    return FileResponse(out, media_type="video/mp4", filename="M4nga-Hindi-Dub.mp4")
