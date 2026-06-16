from __future__ import annotations

import argparse
import base64
import os
import sys
from pathlib import Path
from typing import BinaryIO

from dotenv import load_dotenv
from openai import OpenAI

from build_prompt import BRAND_DEFAULT, PromptRequest, build_prompt
from validate_inputs import (
    parse_bool,
    parse_screenshot_paths,
    size_for_format,
    validate_sam_references,
    validate_screenshots,
)


MODEL = "gpt-image-2"
FORMAT_CHOICES = [
    "reels_cover",
    "youtube_thumbnail",
    "horizontal_post",
    "telegram_landscape",
    "square_post",
    "instagram_feed_portrait",
    "instagram_landscape",
    "dzen_cover",
    "vk_post",
    "universal_social_preview",
    "reels",
    "horizontal",
    "square",
    "youtube",
    "telegram",
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate a Pro Options cover with OpenAI gpt-image-2 only.")
    parser.add_argument("--format", required=True, choices=FORMAT_CHOICES)
    parser.add_argument("--title", required=True)
    parser.add_argument("--subtitle", default="")
    parser.add_argument("--brand", default=BRAND_DEFAULT)
    parser.add_argument("--with-sam", default="false", help="true|false")
    parser.add_argument("--screenshots", default="", help="Comma-separated image paths")
    parser.add_argument("--output", required=True)
    return parser.parse_args()


def _decode_first_image(result) -> bytes:
    try:
        image_base64 = result.data[0].b64_json
    except (AttributeError, IndexError) as exc:
        raise RuntimeError("OpenAI response did not contain base64 image data.") from exc
    if not image_base64:
        raise RuntimeError("OpenAI response contained empty image data.")
    return base64.b64decode(image_base64)


def call_gpt_image_2(client: OpenAI, prompt: str, size: str, image_paths: list[Path]) -> bytes:
    """Call the only allowed image model. Do not add fallbacks here."""
    if image_paths:
        handles: list[BinaryIO] = []
        try:
            handles = [path.open("rb") for path in image_paths]
            result = client.images.edit(
                model=MODEL,
                image=handles,
                prompt=prompt,
                size=size,
                quality="high",
                input_fidelity="high",
                output_format="png",
            )
        finally:
            for handle in handles:
                handle.close()
    else:
        result = client.images.generate(
            model=MODEL,
            prompt=prompt,
            size=size,
            quality="high",
            output_format="png",
        )
    return _decode_first_image(result)


def main() -> int:
    skill_root = Path(__file__).resolve().parents[1]
    load_dotenv(skill_root / ".env")

    args = parse_args()
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("ERROR: OPENAI_API_KEY is not set. No fallback model was used.", file=sys.stderr)
        return 2

    try:
        with_sam = parse_bool(args.with_sam)
        size = size_for_format(args.format)
        screenshot_paths = validate_screenshots(parse_screenshot_paths(args.screenshots))
        sam_paths = validate_sam_references(skill_root) if with_sam else []
        image_inputs = sam_paths + screenshot_paths

        prompt = build_prompt(
            PromptRequest(
                cover_format=args.format,
                title=args.title,
                subtitle=args.subtitle,
                brand=args.brand,
                with_sam=with_sam,
                screenshot_count=len(screenshot_paths),
            )
        )

        output_path = Path(args.output)
        if not output_path.is_absolute():
            output_path = skill_root / output_path
        output_path.parent.mkdir(parents=True, exist_ok=True)

        client = OpenAI(api_key=api_key)
        image_bytes = call_gpt_image_2(client, prompt, size, image_inputs)
        output_path.write_bytes(image_bytes)

        print(f"OK: generated with {MODEL}")
        print(f"Output: {output_path}")
        print(f"Size requested: {size}")
        print(f"Image inputs: {len(image_inputs)}")
        return 0
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        print(f"No fallback model was used. Required model: {MODEL}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
