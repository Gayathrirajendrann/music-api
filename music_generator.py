import random
from midiutil import MIDIFile
import os

# Convert note names to MIDI numbers
NOTE_MAP = {
    "C4": 60, "D4": 62, "E4": 64,
    "F4": 65, "G4": 67, "A4": 69, "B4": 71,
    "C5": 72
}

def get_melody(prompt: str):
    prompt = prompt.lower()

    # 🎂 Happy Birthday melody (simplified)
    if "happy birthday" in prompt:
        return [60, 60, 62, 60, 65, 64,
                60, 60, 62, 60, 67, 65]

    elif "happy" in prompt:
        return [60, 64, 67, 72]  # C major chord

    elif "sad" in prompt:
        return [69, 72, 76]  # A minor

    else:
        notes = list(NOTE_MAP.values())
        return random.choices(notes, k=8)


def create_midi(notes, filename="static/output.mid"):
    os.makedirs("static", exist_ok=True)

    midi = MIDIFile(1)
    midi.addTempo(0, 0, 120)

    time = 0
    for note in notes:
        midi.addNote(0, 0, note, time, 1, 100)
        time += 1

    with open(filename, "wb") as f:
        midi.writeFile(f)

    return filename