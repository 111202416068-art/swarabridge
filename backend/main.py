import os
import uuid
from fastapi import FastAPI, File, Form, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from rapidfuzz import fuzz, process
import edge_tts

from phrases import CORE_PHRASES

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMP_DIR = os.path.join(BASE_DIR, "temp_audio")
STATIC_DIR = os.path.join(BASE_DIR, "static")

os.makedirs(TEMP_DIR, exist_ok=True)
os.makedirs(STATIC_DIR, exist_ok=True)

app = FastAPI(title="Assistive Voice Translator MVP")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

VOICE_ID = "id-ID-GadisNeural"


def match_core_phrase(raw_text: str, threshold: int = 55) -> tuple[str, float, bool]:
    cleaned = raw_text.strip()
    if not cleaned:
        return "", 0.0, False

    result = process.extractOne(cleaned, CORE_PHRASES, scorer=fuzz.WRatio)
    if result is None:
        return cleaned, 0.0, False

    best_phrase, score, _ = result
    if score >= threshold:
        return best_phrase, round(score, 1), True
    return cleaned, round(score, 1), False


async def generate_tts(text: str, output_path: str) -> None:
    communicate = edge_tts.Communicate(text=text, voice=VOICE_ID)
    await communicate.save(output_path)


@app.post("/api/process-speech")
async def process_speech(
    audio: UploadFile | None = File(default=None),
    sample_text: str = Form(default=""),
):
    uid = str(uuid.uuid4())
    output_mp3 = os.path.join(TEMP_DIR, f"{uid}_out.mp3")

    # Sementara pakai sample_text agar pipeline rapidfuzz + edge-tts bisa langsung dites
    raw_transcript = sample_text.strip()
    final_text, similarity_score, is_matched = match_core_phrase(raw_transcript)

    audio_url = None
    if final_text:
        await generate_tts(final_text, output_mp3)
        audio_url = f"/api/audio/{uid}_out.mp3"

    return {
        "raw_transcript": raw_transcript,
        "final_text": final_text,
        "matched_core_phrase": is_matched,
        "similarity_score": similarity_score,
        "audio_url": audio_url,
    }


@app.get("/api/audio/{filename}")
async def get_audio(filename: str):
    file_path = os.path.join(TEMP_DIR, filename)
    if not os.path.exists(file_path):
        return {"error": "File audio tidak ditemukan"}
    return FileResponse(file_path, media_type="audio/mpeg")


app.mount("/", StaticFiles(directory=STATIC_DIR, html=True), name="static")