# 🎵 AI Music Generator API

## 📌 Description

A simple FastAPI-based API that generates music from text prompts using a rule-based melody generator.

---

## 🚀 How to Run

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Open:
http://127.0.0.1:8000/docs

---

## 📡 API Endpoint

POST /generate-music

### Sample Request:

```json
{
  "prompt": "happy birthday"
}
```

### Sample Response:

```json
{
  "result": "static/output.mid"
}
```

---

## 🎵 Output

Generated MIDI file is saved in:

```
static/output.mid
```

---

## 🧠 Approach

* Rule-based melody generation
* MIDI file creation using MIDIUtil
* FastAPI for backend API

---

## 📌 Notes

* MIDI file can be played using VLC or any media player
