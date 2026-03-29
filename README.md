# ⚡ ViralCraft AI

> Gen Z Viral Content Generator — AI se, 5 seconds mein!

Topic daalo → AI 5 viral captions + meme formats + hashtags generate karta hai.
Hindi, English, Hinglish — sab supported!

## Features
- 5 viral captions per topic
- 5 tone options: Funny, Savage, Motivational, Sarcastic, Cute
- 3 language options: Hinglish, English, Hindi
- Best meme format suggestions
- Trending hashtags
- One-click copy

## Quick Start

```bash
# 1. Clone karo
git clone https://github.com/YOUR_USERNAME/viralcraft-ai.git
cd viralcraft-ai

# 2. .env banao
cp .env.example .env
# ANTHROPIC_API_KEY add karo .env mein

# 3. Install karo
python -m venv venv
venv\Scripts\activate   # Windows
pip install -r requirements.txt

# 4. Run karo
uvicorn main:app --reload --port 8000
```

Browser mein kholo: **http://localhost:8000**

## Tech Stack
- Python + FastAPI (backend)
- Claude AI (content generation)
- Vanilla HTML/CSS/JS (frontend)

---
*Built by Nilesh Patel | Powered by Claude AI*
