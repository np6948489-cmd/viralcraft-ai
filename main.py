import os
import anthropic
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, JSONResponse
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="ViralCraft AI")
app.mount("/static", StaticFiles(directory="static"), name="static")

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))


class GenerateRequest(BaseModel):
    topic: str
    tone: str = "funny"
    language: str = "hinglish"


TONE_MAP = {
    "funny":       "extremely funny, witty, relatable humor",
    "savage":      "savage, brutally honest, roast-style humor",
    "motivational":"highly motivating, inspiring, energetic",
    "sarcastic":   "sarcastic, ironic, dry humor",
    "cute":        "cute, wholesome, sweet and heartwarming",
}

LANGUAGE_MAP = {
    "hinglish": "Hinglish (mix of Hindi and English, like Gen Z Indians speak)",
    "english":  "Pure English, Gen Z style with slang",
    "hindi":    "Pure Hindi (Devanagari script)",
}


def build_prompt(topic: str, tone: str, language: str) -> str:
    tone_desc = TONE_MAP.get(tone, "funny")
    lang_desc = LANGUAGE_MAP.get(language, "Hinglish")
    return f"""You are a viral social media content expert for Indian Gen Z audience.

Generate 5 viral meme captions for the topic: "{topic}"

Rules:
- Tone: {tone_desc}
- Language: {lang_desc}
- Each caption must be short (max 2 lines)
- Must be highly shareable and relatable
- Include relevant emojis
- Think like a meme page with 1M+ followers

Also suggest 3 meme formats that would work best (like Drake meme, Distracted boyfriend, etc.)

Format your response EXACTLY like this JSON (no extra text):
{{
  "captions": [
    "caption 1 here",
    "caption 2 here",
    "caption 3 here",
    "caption 4 here",
    "caption 5 here"
  ],
  "meme_formats": [
    "Format 1: explanation",
    "Format 2: explanation",
    "Format 3: explanation"
  ],
  "hashtags": "#tag1 #tag2 #tag3 #tag4 #tag5"
}}"""


@app.get("/", response_class=HTMLResponse)
async def home():
    with open("static/index.html", "r", encoding="utf-8") as f:
        return f.read()


@app.post("/generate")
async def generate(req: GenerateRequest):
    if not req.topic.strip():
        return JSONResponse({"error": "Topic daalo!"}, status_code=400)

    if len(req.topic) > 200:
        return JSONResponse({"error": "Topic bahut lamba hai!"}, status_code=400)

    try:
        message = client.messages.create(
            model="claude-opus-4-5",
            max_tokens=1000,
            messages=[{"role": "user", "content": build_prompt(req.topic, req.tone, req.language)}],
        )

        import json
        raw = message.content[0].text.strip()
        raw = raw.replace("```json", "").replace("```", "").strip()
        data = json.loads(raw)

        return JSONResponse({
            "success": True,
            "captions": data.get("captions", []),
            "meme_formats": data.get("meme_formats", []),
            "hashtags": data.get("hashtags", ""),
            "topic": req.topic,
            "tone": req.tone,
            "language": req.language,
        })

    except Exception as e:
        return JSONResponse({"error": f"AI error: {str(e)}"}, status_code=500)


@app.get("/health")
async def health():
    return {"status": "ok", "message": "ViralCraft AI is live!"}
