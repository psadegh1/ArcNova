from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.schemas import VideoRequest
from app.services.openai_client import PlanningService
from app.services.video_generator import VideoGenerator

app = FastAPI(title="Insta AI Video Maker")
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")
planner = PlanningService()
renderer = VideoGenerator()


@app.get("/", response_class=HTMLResponse)
def index(request: Request) -> HTMLResponse:
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/generate", response_class=HTMLResponse)
def generate(
    request: Request,
    topic: str = Form(...),
    audience: str = Form("General social media users"),
    tone: str = Form("Energetic"),
    duration_seconds: int = Form(20),
    format: str = Form("reel"),
) -> HTMLResponse:
    payload = VideoRequest(
        topic=topic,
        audience=audience,
        tone=tone,
        duration_seconds=duration_seconds,
        format=format,
    )
    plan = planner.create_plan(payload)
    output_video = renderer.render(payload, plan)

    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "plan": plan,
            "video_file": Path(output_video).name,
        },
    )
