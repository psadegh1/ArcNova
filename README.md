# Insta AI Video Maker

A lightweight FastAPI app that generates short-form Instagram video concepts and renders a simple vertical MP4.

## Features
- Generate a content plan (hook, caption, scenes, visual prompts, voiceover) using OpenAI.
- Fallback planning mode if `OPENAI_API_KEY` is not set.
- Render Reel (1080x1920) or Post (1080x1350) draft videos.

## Quickstart
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000 and generate a video.

## Notes
- Renderer currently creates text-based storyboard clips. Replace `VideoGenerator` with your media pipeline for AI images, voiceover, and B-roll.
- For production, run jobs asynchronously (Celery/RQ), store files in object storage, and add auth + rate limiting.
