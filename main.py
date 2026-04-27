from fastapi import FastAPI
from pydantic import BaseModel
from music_generator import get_melody, create_midi
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# ✅ ADD THIS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class PromptRequest(BaseModel):
    prompt: str

@app.post("/generate-music")
def generate_music(req: PromptRequest):
    melody = get_melody(req.prompt)
    file_path = create_midi(melody)

    return {
        "result": file_path,
        "melody": melody
    }