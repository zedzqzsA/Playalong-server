import os, tempfile, subprocess, glob
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

OPEN = [40, 45, 50, 55, 59, 64]  # E A D G B e, low to high (MIDI)
MAX_SECONDS = 240
MAX_FRET = 12


def to_wav(src, dst):
    subprocess.run(["ffmpeg", "-y", "-i", src, "-t", str(MAX_SECONDS), "-ac", "1", "-ar", "22050", dst],
                   check=True, capture_output=True)


def download(url, folder):
    out = os.path.join(folder, "dl.%(ext)s")
    r = subprocess.run(["yt-dlp", "-x", "--no-playlist", "--max-filesize", "60M", "-o", out, url],
                       capture_output=True, text=True)
    files = glob.glob(os.path.join(folder, "dl.*"))
    if r.returncode != 0 or not files:
        raise HTTPException(400, "Could not download that. Upload the audio file instead.")
    return files[0]


def transcribe(wav):
    from basic_pitch.inference import predict
    _, _, events = predict(wav)
    notes = []
    for start, end, pitch, amp, _ in events:
        if
