from __future__ import annotations

import json
import os
from typing import Any

from openai import OpenAI

from app.schemas import VideoPlan, VideoRequest


class PlanningService:
    def __init__(self) -> None:
        api_key = os.getenv("OPENAI_API_KEY")
        self.client = OpenAI(api_key=api_key) if api_key else None

    def create_plan(self, request: VideoRequest) -> VideoPlan:
        if not self.client:
            return self._fallback_plan(request)

        prompt = f"""
Create an Instagram {request.format} plan.
Topic: {request.topic}
Audience: {request.audience}
Tone: {request.tone}
Length in seconds: {request.duration_seconds}

Return valid JSON with keys:
- hook (string)
- caption (string)
- scenes (array of short scene lines)
- visual_prompts (array of image generation prompts, one per scene)
- voiceover (string)
"""

        response = self.client.responses.create(
            model="gpt-4.1-mini",
            input=prompt,
            temperature=0.8,
        )
        text_output = response.output_text
        parsed: dict[str, Any] = json.loads(text_output)
        return VideoPlan(**parsed)

    def _fallback_plan(self, request: VideoRequest) -> VideoPlan:
        scenes = [
            f"Hook shot introducing {request.topic}",
            "Problem + relatable pain point",
            "Fast actionable tip",
            "Before vs after result",
            "Call to action with follow prompt",
        ]
        visual_prompts = [
            f"Cinematic vertical frame for: {scene}, high contrast, social media style"
            for scene in scenes
        ]
        return VideoPlan(
            hook=f"Stop scrolling — this changes how you think about {request.topic}.",
            caption=(
                f"{request.topic} in {request.duration_seconds}s. Save this and share with a friend."
            ),
            scenes=scenes,
            visual_prompts=visual_prompts,
            voiceover=" ".join(scenes),
        )
