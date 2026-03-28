from __future__ import annotations

from pathlib import Path

from moviepy import ColorClip, CompositeVideoClip, TextClip

from app.schemas import VideoPlan, VideoRequest


class VideoGenerator:
    def __init__(self, output_dir: str = "generated") -> None:
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def render(self, request: VideoRequest, plan: VideoPlan) -> str:
        # Placeholder renderer that creates a vertical teaser with text scenes.
        # Replace with image/video assets from your AI media pipeline.
        width, height = (1080, 1920) if request.format == "reel" else (1080, 1350)
        total = max(request.duration_seconds, len(plan.scenes) * 2)
        scene_length = total / len(plan.scenes)

        base = ColorClip((width, height), color=(14, 16, 25), duration=total)
        overlays = [base]

        for index, scene in enumerate(plan.scenes):
            clip = (
                TextClip(
                    text=scene,
                    font_size=68,
                    color="white",
                    size=(int(width * 0.86), int(height * 0.7)),
                    method="caption",
                    text_align="center",
                )
                .with_position("center")
                .with_start(index * scene_length)
                .with_duration(scene_length)
            )
            overlays.append(clip)

        final = CompositeVideoClip(overlays)
        filename = f"{request.topic.lower().replace(' ', '_')}_{request.format}.mp4"
        output_path = self.output_dir / filename
        final.write_videofile(str(output_path), fps=24, codec="libx264", audio=False, logger=None)
        return str(output_path)
