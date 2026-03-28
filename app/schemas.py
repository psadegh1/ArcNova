from pydantic import BaseModel, Field


class VideoRequest(BaseModel):
    topic: str = Field(..., min_length=3, max_length=120)
    audience: str = Field(default="General social media users", max_length=120)
    tone: str = Field(default="Energetic", max_length=80)
    duration_seconds: int = Field(default=20, ge=6, le=90)
    format: str = Field(default="reel", pattern="^(reel|post)$")


class VideoPlan(BaseModel):
    hook: str
    caption: str
    scenes: list[str]
    visual_prompts: list[str]
    voiceover: str
