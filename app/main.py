from pathlib import Path

from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

GENERATED_DIR = Path("generated")
GENERATED_DIR.mkdir(parents=True, exist_ok=True)

app = FastAPI()
app.mount("/generated", StaticFiles(directory=str(GENERATED_DIR)), name="generated")

templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "video_file": None})


@app.post("/", response_class=HTMLResponse)
async def generate_video(request: Request, video_file: str = Form(...)):
    return templates.TemplateResponse(
        "index.html",
        {"request": request, "video_file": video_file},
    )
